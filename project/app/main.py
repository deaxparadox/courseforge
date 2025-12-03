import asyncio
from concurrent.futures import ThreadPoolExecutor
import json
import typing
from traceback import format_exc

from mailbox import Message
from fastapi import (
    Depends, 
    FastAPI,
    status
)
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from sqlalchemy import desc

from .demo.controller import demo_controller
from .dependencies import get_user_by_mail
from .database import get_db
from .models import (
    Messages,
    Sessions,
    Users
)
from .schema import (
    AboutMe,
    AboutMeMiniOfferCombined,
    BonusList,
    ChoosingNiche,
    ContentRollsIdeas,
    ContentRollScript,
    CourseStructure,
    CourseTopic,
    CreatingContent,
    EvergreenProduct,
    ExpertActions,
    ExpertActivities,
    GenerateCourse,
    LeadMagnetContent,
    LifeStory,
    LiveProduct,
    MarketResearch,
    MiniOffer,
    PackagingProcess,
    ProductLadder,
    QuestionBase,
    SaleVideoScript,
    SalesPages,
    SalesEmails,
    SubscriptionProductStructure,
    TargetGroup,
    UserRegisterBase,
    WebinarTitleContent
)
from .prompts import (
    about_me_prompt,
    about_me_prompt_embedding,
    about_me_mini_offer_combined,
    about_me_mini_offer_combined_embedding,
    bonus_list_prompt,
    bonus_list_prompt_embedding,
    chatbot_prompt,
    choosing_niche_prompt,
    choosing_niche_prompt_embedding,
    content_rolls_ideas_prompt,
    content_rolls_ideas_prompt_embedding,
    content_roll_script_prompt,
    content_roll_script_prompt_embedding,
    course_structure_prompt,
    course_structure_prompt_embedded,
    course_topic_problem_prompt,
    course_topic_problem_prompt_embedding,
    creating_content_prompt,
    creating_content_prompt_embedding,
    evergreen_product_prompt,
    evergreen_product_prompt_embedding,
    expert_actions_prompt,
    expert_actions_prompt_embedding,
    expert_activities_prompt,
    expert_activities_prompt_embedding,
    generate_course_prompt,
    generate_course_prompt_embedding,
    lead_magnet_content_prompt,
    lead_magnet_content_prompt_embedding,
    life_story_prompt,
    life_story_prompt_embedding,
    live_product_prompt,
    live_product_prompt_embedding,
    main_system_prompt,
    market_research_prompt,
    market_research_prompt_embedding,
    mini_offer_prompt,
    mini_offer_prompt_embedding,
    packaging_process_prompt,
    packaging_process_prompt_embedding,
    product_ladder_prompt,
    product_ladder_prompt_embedding,
    sale_video_script_prompt,
    sale_video_script_prompt_embedding,
    subscription_product_structure_prompt,
    subscription_product_structure_prompt_embedding,
    target_group_prompt,
    target_group_prompt_embedding,
    webinar_title_content_prompt,
    webinar_title_content_prompt_embedding,
    sales_pages_prompt,
    sales_pages_prompt_embedding,
    sales_emails_prompt,
    sales_emails_prompt_embedding,
)
from .utils import (
    create_message,
    get_history,
    get_or_create_session,
    save_query_and_response,
)
from .services.openrouter_service import get_gpt_response, summarize_text
from .services.openai_service import generate_user_message_embedding
from .services.pinecone_service import (
    query_pinecone,
    store_user_message_embedding 
)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Range", "Content-Length", "Accept-Ranges"]  # Important for range requests
)
app.mount(
    "/static",
    StaticFiles(
        directory='static',
        check_dir=True,
        html=True
    ),
    name='static'
)


@app.get("/", response_class=JSONResponse)
async def home():
    return JSONResponse(
        content={"message": "Welcome to the Course Creation Assistant API"}, status_code=200
    )


@app.post('/register')
async def register_user(register_base: UserRegisterBase, db: Session = Depends(get_db)):
    try:
        results = db.query(Users).filter_by(email=register_base.email).exists()
        if results:
            return JSONResponse(content={"error": "User already exists"}, status_code=status.HTTP_400_BAD_REQUEST)
        
        user = Users(email=register_base.email)
        db.add(user)
        db.commit()
        db.refresh(user)
        return JSONResponse(content={"message": "User registered successfully"}, status_code=status.HTTP_202_ACCEPTED)
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing register: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)
    
    
@app.post("/create-session", response_class=JSONResponse)
async def create_session(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        user: Users = dep.get("user")
        db: Session = dep.get('db')
        session = await get_or_create_session(user, db, "create")
        return JSONResponse(content={"message": "New session created successfully"}, status_code=status.HTTP_201_CREATED)
    except Exception as e:
        print(format_exc())
        return JSONResponse(content={"error": "Error creating new session"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    
@app.post('/chat', response_class=JSONResponse)
async def chat_now(dep = Depends(get_user_by_mail)):
    try:
        question_base: QuestionBase = QuestionBase(**(dep.get('request_schema')))
        user: Users = dep.get('user')
        db: Session = dep.get('db')
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        user_query, result = await get_gpt_response(
            question=question_base.question, 
            system_prompt=chatbot_prompt, 
            history=last_histories
        )
        # result_list = ["".join([line, "<br>"]) for line in result.split("\n") if line.strip() if line.strip()]
        message = await save_query_and_response(
            user_query=user_query, 
            assistant_response=result, 
            db=db, 
            user=user,
            session=session
        )
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result}, status_code=200) 
    except Exception as e:
        print(format_exc())
        return JSONResponse(content={"error": f"Error chat: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/demo/chat")
async def chat(dep = Depends(get_user_by_mail)):
    try:
        return await demo_controller(dep)
    except Exception as e:
        print(format_exc())
        return JSONResponse(
            content={"error": f"Error processing demo chat: {str(e)}"},
            status_code=404
        )


@app.post("/module1/choosing-niche")
async def choosing_niche(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: ChoosingNiche = ChoosingNiche(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        response = await query_pinecone(choosing_niche_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=choosing_niche_prompt,
            placeholders={
                "target_group": request.target_group,
                "problem": request.problem,
                "benefit": request.benefit,
                "embedded_data": response
            },
            system_prompt=main_system_prompt,
            history=last_histories
        )
        # result_list = [line.strip() for line in result.split("\n") if line.strip()]
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result}, status_code=200) 
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing choose niche: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module1/market-research")
async def market_research(dep = Depends(get_user_by_mail)):
    try:
        request: MarketResearch = MarketResearch(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        response = await query_pinecone(market_research_prompt_embedding.format(niche=request.niche))
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=market_research_prompt, 
            placeholders={
                "niche": request.niche,
                "embedded_data": response
            },
            history=last_histories
        )
        # result_list = [line.strip() for line in result.split("\n") if line.strip()]
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing market research: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module1/target-group")
async def target_group(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail),
):
    try:
        request: TargetGroup = TargetGroup(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        response = await query_pinecone(target_group_prompt_embedding.format(niche=request.niche))
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=target_group_prompt,
            placeholders={
                "niche": request.niche,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing target group: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module1/course-topic")
async def course_topic(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: CourseTopic = CourseTopic(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        response = await query_pinecone(course_topic_problem_prompt_embedding.format(niche=request.niche))
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=course_topic_problem_prompt,
            placeholders={
                "niche": request.niche,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing course topic: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module1/generate-course")
async def generate_course(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: GenerateCourse = GenerateCourse(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        response = await query_pinecone(generate_course_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=generate_course_prompt,
            placeholders={
                "profession": request.profession,
                "passions": request.passions,
                "transformation": request.transformation,
                "trends": request.trends,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing generate course: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module2/live-product-ideas")
async def live_product(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: LiveProduct = LiveProduct(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        response = await query_pinecone(
            live_product_prompt_embedding
        )
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=live_product_prompt,
            placeholders={
                "niche": request.niche,
                "problems_list": request.problems_list,
                "target_group_description": request.target_group_description,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
            return JSONResponse(content={"error": f"Error processing live product idea: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module2/evergreen-product-ideas")
async def evergreen_product(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: EvergreenProduct = EvergreenProduct(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(
            evergreen_product_prompt_embedding
        )
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=evergreen_product_prompt,
            placeholders={
                "niche": request.niche,
                "problems_list": request.problems_list,
                "target_group_description": request.target_group_description,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing evergreen product: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module2/product-ladder")
async def product_ladder(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: ProductLadder = ProductLadder(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(
            product_ladder_prompt_embedding
        )
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=product_ladder_prompt,
            placeholders={
                "niche": request.niche,
                "problems_list": request.problems_list,
                "target_group_description": request.target_group_description,
                "embedded_data": response
            },
            history=last_histories
            
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing product ladder: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module2/course-structure")
async def course_structure(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: CourseStructure = CourseStructure(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(
            course_structure_prompt_embedded
        )
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=course_structure_prompt,
            placeholders={
                "product_type": request.product_type,
                "product_title": request.product_title,
                "key_promise": request.key_promise,
                "niche": request.niche,
                "main_problem": request.main_problem,
                "audience": request.audience,
                "current_skills": request.current_skills,
                "target_skills": request.target_skills,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing course structure: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module2/subscription-product-structure")
async def subscription_product_structure(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: SubscriptionProductStructure = SubscriptionProductStructure(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(subscription_product_structure_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=subscription_product_structure_prompt,
            placeholders={
                "product_title": request.product_title,
                "key_promise": request.key_promise,
                "niche": request.niche,
                "main_problem": request.main_problem,
                "audience": request.audience,
                "current_skills": request.current_skills,
                "target_skills": request.target_skills,
                "pillar_1": request.pillar_1,
                "pillar_2": request.pillar_2,
                "pillar_3": request.pillar_3,
                "pillar_4": request.pillar_4,
                "general_topic": request.general_topic,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing subscription product structure: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)

    
@app.post("/module2/packaging-process")
async def packaging_process(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: PackagingProcess = PackagingProcess(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(packaging_process_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=packaging_process_prompt,
            placeholders={
                "course_title": request.course_title,
                "niche": request.niche,
                "main_problem": request.main_problem,
                "target_outcome": request.target_outcome,
                "num_stages": request.num_stages,
                "process_name_type": request.process_name_type,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing package processing: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module3/life-story")
async def life_story(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: LifeStory = LifeStory(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(life_story_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=life_story_prompt,
            placeholders={
                "starting_point": request.starting_point,
                "problem": request.problem,
                "breakthrough": request.breakthrough,
                "path": request.path,
                "result": request.result,
                "key_trait": request.key_trait,
                "moral": request.moral,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing left story: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module3/expert-actions")
async def expert_actions(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: ExpertActions = ExpertActions(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(expert_actions_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=expert_actions_prompt,
            placeholders={
                "niche": request.niche,
                "target_group": request.target_group,
                "problems": request.problems,
                "outcomes": request.outcomes,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing expert action: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module3/expert-activities")
async def expert_activities(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: ExpertActivities = ExpertActivities(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(expert_activities_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=expert_activities_prompt,
            placeholders={
                "niche": request.niche,
                "experience_achievements": request.experience_achievements,
                "methodology_approach": request.methodology_approach,
                "target_group": request.target_group,
                "problems": request.problems,
                "exposure_forms": request.exposure_forms,
                "geographical_scope": request.geographical_scope,
                "languages": request.languages,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing expert activites: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module3/creating-content")
async def creating_content(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: CreatingContent = CreatingContent(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        response = await query_pinecone(creating_content_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=creating_content_prompt,
            placeholders={
                "platform": request.platform,
                "frequency": request.frequency,
                "niche": request.niche,
                "audience": request.audience,
                "formats": request.formats,
                "categories": request.categories,
                "expertise": request.expertise,
                "problems": request.problems,
                "tone": request.tone,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing creating content: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)



@app.post("/module4/content-rolls-ideas")
async def content_rolls_ideas(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: ContentRollsIdeas = ContentRollsIdeas(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(content_rolls_ideas_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=content_rolls_ideas_prompt,
            placeholders={
                "niche": request.niche,
                "audience": request.audience,
                "problems": request.problems,
                "topics": request.topics,
                "offer_type": request.offer_type,
                "offer_title": request.offer_title,
                "reel_types": request.reel_types,
                "tone": request.tone,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing content role idea: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module4/content-roll-script")
async def content_roll_script(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: ContentRollScript = ContentRollScript(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(content_roll_script_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=content_roll_script_prompt,
            placeholders={
                "niche": request.niche,
                "offer_type": request.offer_type,
                "offer_title": request.offer_title,
                "offer_promise": request.offer_promise,
                "offer_link": request.offer_link,
                "audience": request.audience,
                "pain_point": request.pain_point,
                "goal": request.goal,
                "awareness_level": request.awareness_level,
                "reel_topic": request.reel_topic,
                "reel_tips": request.reel_tips,
                "expertise": request.expertise,
                "tone": request.tone,
                "sales_style": request.sales_style,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing content roll script: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module4/lead-magnet-content")
async def lead_magnet_content(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: LeadMagnetContent = LeadMagnetContent(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(lead_magnet_content_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=lead_magnet_content_prompt,
            placeholders={
                "lead_magnet_type": request.lead_magnet_type,
                "lead_magnet_title": request.lead_magnet_title,
                "topic": request.topic,
                "promise": request.promise,
                "audience": request.audience,
                "problem": request.problem,
                "goal": request.goal,
                "awareness": request.awareness,
                "objections": request.objections,
                "topics": request.topics,
                "unique_approach": request.unique_approach,
                "benefits": request.benefits,
                "includes_tools": request.includes_tools,
                "tone": request.tone,
                "header_styles": request.header_styles,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing lead magnet: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)



@app.post("/module4/about-me-combined-mini-offer", tags=["module4", "marketing-funnel", "about-me"])
async def about_me_combined_mini_offer(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: AboutMeMiniOfferCombined = AboutMeMiniOfferCombined(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(about_me_mini_offer_combined_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=about_me_mini_offer_combined,
            placeholders={
                "name_surname": request.name_surname,
                "specialization": request.specialization,
                "target_group": request.target_group,
                "help_with": request.help_with,
                "years_experience": request.years_experience,
                "main_achievements": request.main_achievements,
                "education_certifications": request.education_certifications,
                "methodology_system": request.methodology_system,
                "niche": request.niche,
                "clients_number": request.clients_number,
                "customer_results": request.customer_results,
                "awards_honors": request.awards_honors,
                "publications": request.publications,
                "speeches_lectures": request.speeches_lectures,
                "media_interviews": request.media_interviews,
                "cooperation_forms": request.cooperation_forms,
                "current_clients": request.current_clients,
                "own_projects": request.own_projects,
                "motto_philosophy": request.motto_philosophy,
                "tone": request.tone,
                "perspective": request.perspective,
                "length": request.length,
                "highlight_items": request.highlight_items,
                "mini_offer_type": request.mini_offer_type,
                "mini_offer_title": request.mini_offer_title,
                "key_promise": request.key_promise,
                "content_format": request.content_format,
                "pain_point": request.pain_point,
                "key_elements": request.key_elements,
                "unique_value": request.unique_value,
                "benefits": request.benefits,
                "bonuses": request.bonuses,
                "sales_style": request.sales_style,
                # embedded data
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing About me: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)



@app.post("/module4/about-me", tags=["module4", "marketing-funnel"])
async def about_me(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    return await about_me_combined_mini_offer(dep=dep)
    try:
        request: AboutMe = AboutMe(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(about_me_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=about_me_prompt,
            placeholders={
                "name_surname": request.name_surname,
                "specialization": request.specialization,
                "target_group": request.target_group,
                "help_with": request.help_with,
                "years_experience": request.years_experience,
                "main_achievements": request.main_achievements,
                "education_certifications": request.education_certifications,
                "methodology_system": request.methodology_system,
                "niche": request.niche,
                "clients_number": request.clients_number,
                "customer_results": request.customer_results,
                "awards_honors": request.awards_honors,
                "publications": request.publications,
                "speeches_lectures": request.speeches_lectures,
                "media_interviews": request.media_interviews,
                "cooperation_forms": request.cooperation_forms,
                "current_clients": request.current_clients,
                "own_projects": request.own_projects,
                "motto_philosophy": request.motto_philosophy,
                "tone": request.tone,
                "perspective": request.perspective,
                "length": request.length,
                "highlight_items": request.highlight_items,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing About me: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module5/mini-offer")
async def mini_offer(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: MiniOffer = MiniOffer(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(mini_offer_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=mini_offer_prompt,
            placeholders={
                "mini_offer_type": request.mini_offer_type,
                "mini_offer_title": request.mini_offer_title,
                "niche": request.niche,
                "key_promise": request.key_promise,
                "content_format": request.content_format,
                "target_group": request.target_group,
                "pain_point": request.pain_point,
                "key_elements": request.key_elements,
                "unique_value": request.unique_value,
                "benefits": request.benefits,
                "bonuses": request.bonuses,
                "tone": request.tone,
                "sales_style": request.sales_style,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing mini offer: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module5/bonus-list")
async def bonus_list(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: BonusList = BonusList(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(bonus_list_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=bonus_list_prompt,
            placeholders={
                "course_name": request.course_name,
                "main_topic": request.main_topic,
                "target_group": request.target_group,
                "starting_point": request.starting_point,
                "main_objective": request.main_objective,
                "main_challenges": request.main_challenges,
                "main_modules": request.main_modules,
                "key_skills": request.key_skills,
                "related_topics": request.related_topics,
                "next_steps": request.next_steps,
                "additional_skills": request.additional_skills,
                "other_problems": request.other_problems,
                "preferred_formats": request.preferred_formats,
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing bonus list: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module5/sale-video-script", tags=["module5", "sales", "video-script"])
async def sale_video_script(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: SaleVideoScript = SaleVideoScript(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(sale_video_script_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=sale_video_script_prompt,
            placeholders={
                # Course Information
                "course_name": request.course_name,
                "main_topic": request.main_topic,
                "target_group": request.target_group,
                "main_problem": request.main_problem,
                "main_promise": request.main_promise,
                "course_price": request.course_price,
                "course_duration": request.course_duration,
                "course_format": request.course_format,
                # Host Information
                "host_name": request.host_name,
                "industry_experience": request.industry_experience,
                "key_competencies": request.key_competencies,
                "breakthrough_story": request.breakthrough_story,
                "unique_methodology": request.unique_methodology,
                # Results and Social Proof
                "clients_number": request.clients_number,
                "customer_results": request.customer_results,
                "best_testimonials": request.best_testimonials,
                "case_study": request.case_study,
                "awards_honors": request.awards_honors,
                # Course Content
                "main_modules": request.main_modules,
                "valuable_elements": request.valuable_elements,
                "tools_materials": request.tools_materials,
                "support_description": request.support_description,
                # Bonuses
                "bonuses_list": request.bonuses_list,
                "bonuses_value": request.bonuses_value,
                "highlight_bonus": request.highlight_bonus,
                # Urgency Elements
                "time_limit": request.time_limit,
                "quantity_limit": request.quantity_limit,
                "limit_justification": request.limit_justification,
                "delay_consequences": request.delay_consequences,
                # Competition and Comparisons
                "alternative_solutions_price": request.alternative_solutions_price,
                "cost_of_not_solving": request.cost_of_not_solving,
                "unique_advantages": request.unique_advantages,
                # Warranty and Security
                "warranty_type": request.warranty_type,
                "warranty_terms": request.warranty_terms,
                "additional_assurances": request.additional_assurances,
                # Stylistic Preferences
                "recording_tone": request.recording_tone,
                "communication_style": request.communication_style,
                "main_emotions": request.main_emotions,
                # Sample Transcripts
                "sample_transcripts": request.sample_transcripts or "No sample transcripts provided.",
                # Embedded data
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing sale video script: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module5/webinar", tags=["module5", "sales", "webinar"])
async def webinar_title_content(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        request: WebinarTitleContent = WebinarTitleContent(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get('session')
        last_histories = await get_history(user, session, db)
        
        response = await query_pinecone(webinar_title_content_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=webinar_title_content_prompt,
            placeholders={
                # Course/Product Information
                "course_name": request.course_name,
                "main_topics": request.main_topics,
                "main_promise": request.main_promise,
                "course_price": request.course_price,
                # Customer Information
                "target_group": request.target_group,
                "main_problems": request.main_problems,
                "main_desires": request.main_desires,
                "awareness_level": request.awareness_level,
                # Webinar Content Guidelines
                "limiting_beliefs": request.limiting_beliefs,
                "global_opportunities": request.global_opportunities,
                "systems_technologies": request.systems_technologies,
                # Title Preferences
                "title_type": request.title_type,
                "keywords": request.keywords,
                "tone": request.tone,
                # Embedded data
                "embedded_data": response
            },
            history=last_histories
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(user_query_response_json)
        await store_user_message_embedding(user.id, message.id, user_message_embedding, text=user_query_response_json, session_id=session.id)
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": f"Error processing webinar title content: {str(e)}"}, status_code=status.HTTP_400_BAD_REQUEST)


@app.post("/module5/sales-pages", tags=["module5", "sales", "sales-pages"])
async def sales_pages(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail)
):
    try:
        print("sales_pages")
        request = SalesPages(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get("session")
        last_histories = await get_history(user, session, db)

        response = await query_pinecone(sales_pages_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=sales_pages_prompt,
            placeholders={
                "target_group": request.target_group,
                "product_name": request.product_name,
                "transformation": request.transformation,
                "usp": request.usp,
                "brand_value_proposition": request.brand_value_proposition,
                "speech_style": request.speech_style,
                "core_product_promise": request.core_product_promise,
                "product_price": request.product_price,
                "main_benefits": request.main_benefits,
                "key_features": request.key_features,
                "best_testimonials": request.best_testimonials,
                "warranty": request.warranty,
                "urgency_elements": request.urgency_elements,
                "communication_examples": request.communication_examples,
                "embedded_data": response,
            },
            history=last_histories,
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(
            user_query_response_json
        )
        await store_user_message_embedding(
            user.id,
            message.id,
            user_message_embedding,
            text=user_query_response_json,
            session_id=session.id,
        )
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(
            content={"error": f"Error processing sales pages: {str(e)}"},
            status_code=status.HTTP_400_BAD_REQUEST,
        )


@app.post("/module5/sales-emails", tags=["module5", "sales", "sales-emails"])
async def sales_emails(
    dep: tuple[typing.Any, Users, Session] = Depends(get_user_by_mail),
):
    try:
        request = SalesEmails(**(dep.get("request_schema")))
        user = dep.get("user")
        db: Session = dep.get("db")
        session: Sessions = dep.get("session")
        last_histories = await get_history(user, session, db)

        response = await query_pinecone(sales_emails_prompt_embedding)
        response = await summarize_text(response)
        user_query, result = await get_gpt_response(
            prompt_template=sales_emails_prompt,
            placeholders={
                "target_group": request.target_group,
                "product_name": request.product_name,
                "transformation": request.transformation,
                "usp": request.usp,
                "brand_value_proposition": request.brand_value_proposition,
                "speech_style": request.speech_style,
                "core_product_promise": request.core_product_promise,
                "product_price": request.product_price,
                "main_benefits": request.main_benefits,
                "key_features": request.key_features,
                "best_testimonials": request.best_testimonials,
                "warranty": request.warranty,
                "urgency_elements": request.urgency_elements,
                "communication_examples": request.communication_examples,
                "email_type": request.email_type,
                "embedded_data": response,
            },
            history=last_histories,
        )
        message = await save_query_and_response(user_query, result, db, user, session)
        user_query_response = await create_message(user_query, result)
        user_query_response_json = json.dumps(user_query_response)
        user_message_embedding = await generate_user_message_embedding(
            user_query_response_json
        )
        await store_user_message_embedding(
            user.id,
            message.id,
            user_message_embedding,
            text=user_query_response_json,
            session_id=session.id,
        )
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(
            content={"error": f"Error processing sales emails: {str(e)}"},
            status_code=status.HTTP_400_BAD_REQUEST,
        )
