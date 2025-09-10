from pydantic import BaseModel

    
class UserRegisterBase(BaseModel):
    email: str

class QuestionBase(UserRegisterBase):
    question: str


class ChoosingNiche(UserRegisterBase):
    target_group: str
    problem: str
    benefit: str

class MarketResearch(UserRegisterBase):
    niche: str

class TargetGroup(UserRegisterBase):
    niche: str

class CourseTopic(UserRegisterBase):
    niche: str


class GenerateCourse(UserRegisterBase):
    profession: str
    passions: str
    transformation: str
    trends: str
    
class LiveProduct(UserRegisterBase):
    niche: str
    problems_list: str
    target_group_description: str
    
class EvergreenProduct(UserRegisterBase):
    niche: str
    problems_list: str
    target_group_description: str
    
class ProductLadder(UserRegisterBase):
    niche: str
    problems_list: str
    target_group_description: str
    
class CourseStructure(UserRegisterBase):
    product_type: str
    product_title: str
    key_promise: str
    niche: str
    main_problem: str
    audience: str
    current_skills: str
    target_skills: str
    
class SubscriptionProductStructure(UserRegisterBase):
    product_title: str
    key_promise: str
    niche: str
    main_problem: str
    audience: str
    current_skills: str
    target_skills: str
    pillar_1: str
    pillar_2: str
    pillar_3: str
    pillar_4: str
    general_topic: str
    
class PackagingProcess(UserRegisterBase):
    course_title: str
    niche: str
    main_problem: str
    target_outcome: str
    num_stages: str
    process_name_type: str
    
class LifeStory(UserRegisterBase):
    starting_point: str
    problem: str
    breakthrough: str
    path: str
    result: str
    key_trait: str
    moral: str
    
class ExpertActions(UserRegisterBase):
    niche: str
    target_group: str
    problems: str
    outcomes: str
    
class ExpertActivities(UserRegisterBase):
    niche: str
    experience_achievements: str
    methodology_approach: str
    target_group: str
    problems: str
    exposure_forms: str
    geographical_scope: str
    languages: str
    
class CreatingContent(UserRegisterBase):
    platform: str
    frequency: str
    niche: str
    audience: str
    formats: str
    categories: str
    expertise: str
    problems: str
    tone: str
    
class ContentRollsIdeas(UserRegisterBase):
    niche: str
    audience: str
    problems: str
    topics: str
    offer_type: str
    offer_title: str
    reel_types: str
    tone: str
    
class ContentRollScript(UserRegisterBase):
    niche: str
    offer_type: str
    offer_title: str
    offer_promise: str
    offer_link: str
    audience: str
    pain_point: str
    goal: str
    awareness_level: str
    reel_topic: str
    reel_tips: str
    expertise: str
    tone: str
    sales_style: str
    
class LeadMagnetContent(UserRegisterBase):
    lead_magnet_type: str
    lead_magnet_title: str
    topic: str
    promise: str
    audience: str
    problem: str
    goal: str
    awareness: str
    objections: str
    topics: str
    unique_approach: str
    benefits: str
    includes_tools: str
    tone: str
    header_styles: str
    
class AboutMe(UserRegisterBase):
    name_surname: str
    specialization: str
    target_group: str
    help_with: str
    years_experience: str
    main_achievements: str
    education_certifications: str
    methodology_system: str
    niche: str
    clients_number: str
    customer_results: str
    awards_honors: str
    publications: str
    speeches_lectures: str
    media_interviews: str
    cooperation_forms: str
    current_clients: str
    own_projects: str
    motto_philosophy: str
    tone: str
    perspective: str
    length: str
    highlight_items: str
    
class MiniOffer(UserRegisterBase):
    mini_offer_type: str
    mini_offer_title: str
    niche: str
    key_promise: str
    content_format: str
    target_group: str
    pain_point: str
    key_elements: str
    unique_value: str
    benefits: str
    bonuses: str
    tone: str
    sales_style: str
    
