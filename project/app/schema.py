from typing import Optional
from pydantic import BaseModel

    
class UserRegisterBase(BaseModel):
    email: str

class QuestionBase(UserRegisterBase):
    question: Optional[str]


class ChoosingNiche(UserRegisterBase):
    target_group: Optional[str]
    problem: Optional[str]
    benefit: Optional[str]

class MarketResearch(UserRegisterBase):
    niche: Optional[str]

class TargetGroup(UserRegisterBase):
    niche: Optional[str]

class CourseTopic(UserRegisterBase):
    niche: Optional[str]


class GenerateCourse(UserRegisterBase):
    profession: Optional[str]
    passions: Optional[str]
    transformation: Optional[str]
    trends: Optional[str]
    
class LiveProduct(UserRegisterBase):
    niche: Optional[str]
    problems_list: Optional[str]
    target_group_description: Optional[str]
    
class EvergreenProduct(UserRegisterBase):
    niche: Optional[str]
    problems_list: Optional[str]
    target_group_description: Optional[str]
    
class ProductLadder(UserRegisterBase):
    niche: Optional[str]
    problems_list: Optional[str]
    target_group_description: Optional[str]
    
class CourseStructure(UserRegisterBase):
    product_type: Optional[str]
    product_title: Optional[str]
    key_promise: Optional[str]
    niche: Optional[str]
    main_problem: Optional[str]
    audience: Optional[str]
    current_skills: Optional[str]
    target_skills: Optional[str]
    
class SubscriptionProductStructure(UserRegisterBase):
    product_title: Optional[str]
    key_promise: Optional[str]
    niche: Optional[str]
    main_problem: Optional[str]
    audience: Optional[str]
    current_skills: Optional[str]
    target_skills: Optional[str]
    pillar_1: Optional[str]
    pillar_2: Optional[str]
    pillar_3: Optional[str]
    pillar_4: Optional[str]
    general_topic: Optional[str]
    
class PackagingProcess(UserRegisterBase):
    course_title: Optional[str]
    niche: Optional[str]
    main_problem: Optional[str]
    target_outcome: Optional[str]
    num_stages: Optional[str]
    process_name_type: Optional[str]
    
class LifeStory(UserRegisterBase):
    starting_point: Optional[str]
    problem: Optional[str]
    breakthrough: Optional[str]
    path: Optional[str]
    result: Optional[str]
    key_trait: Optional[str]
    moral: Optional[str]
    
class ExpertActions(UserRegisterBase):
    niche: Optional[str]
    target_group: Optional[str]
    problems: Optional[str]
    outcomes: Optional[str]
    
class ExpertActivities(UserRegisterBase):
    niche: Optional[str]
    experience_achievements: Optional[str]
    methodology_approach: Optional[str]
    target_group: Optional[str]
    problems: Optional[str]
    exposure_forms: Optional[str]
    geographical_scope: Optional[str]
    languages: Optional[str]
    
class CreatingContent(UserRegisterBase):
    platform: Optional[str]
    frequency: Optional[str]
    niche: Optional[str]
    audience: Optional[str]
    formats: Optional[str]
    categories: Optional[str]
    expertise: Optional[str]
    problems: Optional[str]
    tone: Optional[str]
    
class ContentRollsIdeas(UserRegisterBase):
    niche: Optional[str]
    audience: Optional[str]
    problems: Optional[str]
    topics: Optional[str]
    offer_type: Optional[str]
    offer_title: Optional[str]
    reel_types: Optional[str]
    tone: Optional[str]
    
class ContentRollScript(UserRegisterBase):
    niche: Optional[str]
    offer_type: Optional[str]
    offer_title: Optional[str]
    offer_promise: Optional[str]
    offer_link: Optional[str]
    audience: Optional[str]
    pain_point: Optional[str]
    goal: Optional[str]
    awareness_level: Optional[str]
    reel_topic: Optional[str]
    reel_tips: Optional[str]
    expertise: Optional[str]
    tone: Optional[str]
    sales_style: Optional[str]
    
class LeadMagnetContent(UserRegisterBase):
    lead_magnet_type: Optional[str]
    lead_magnet_title: Optional[str]
    topic: Optional[str]
    promise: Optional[str]
    audience: Optional[str]
    problem: Optional[str]
    goal: Optional[str]
    awareness: Optional[str]
    objections: Optional[str]
    topics: Optional[str]
    unique_approach: Optional[str]
    benefits: Optional[str]
    includes_tools: Optional[str]
    tone: Optional[str]
    header_styles: Optional[str]
    
class AboutMe(UserRegisterBase):
    name_surname: Optional[str]
    specialization: Optional[str]
    target_group: Optional[str]
    help_with: Optional[str]
    years_experience: Optional[str]
    main_achievements: Optional[str]
    education_certifications: Optional[str]
    methodology_system: Optional[str]
    niche: Optional[str]
    clients_number: Optional[str]
    customer_results: Optional[str]
    awards_honors: Optional[str]
    publications: Optional[str]
    speeches_lectures: Optional[str]
    media_interviews: Optional[str]
    cooperation_forms: Optional[str]
    current_clients: Optional[str]
    own_projects: Optional[str]
    motto_philosophy: Optional[str]
    tone: Optional[str]
    perspective: Optional[str]
    length: Optional[str]
    highlight_items: Optional[str]
    
class MiniOffer(UserRegisterBase):
    mini_offer_type: Optional[str]
    mini_offer_title: Optional[str]
    niche: Optional[str]
    key_promise: Optional[str]
    content_format: Optional[str]
    target_group: Optional[str]
    pain_point: Optional[str]
    key_elements: Optional[str]
    unique_value: Optional[str]
    benefits: Optional[str]
    bonuses: Optional[str]
    tone: Optional[str]
    sales_style: Optional[str]
    
