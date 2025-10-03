from typing import Optional
from pydantic import BaseModel

    
class UserRegisterBase(BaseModel):
    email: str

class QuestionBase(UserRegisterBase):
    question: Optional[str] = None


class ChoosingNiche(UserRegisterBase):
    target_group: Optional[str] = None
    problem: Optional[str] = None
    benefit: Optional[str] = None

class MarketResearch(UserRegisterBase):
    niche: Optional[str] = None

class TargetGroup(UserRegisterBase):
    niche: Optional[str] = None

class CourseTopic(UserRegisterBase):
    niche: Optional[str] = None


class GenerateCourse(UserRegisterBase):
    profession: Optional[str] = None
    passions: Optional[str] = None
    transformation: Optional[str] = None
    trends: Optional[str] = None
    
class LiveProduct(UserRegisterBase):
    niche: Optional[str] = None
    problems_list: Optional[str] = None
    target_group_description: Optional[str] = None
    
class EvergreenProduct(UserRegisterBase):
    niche: Optional[str] = None
    problems_list: Optional[str] = None
    target_group_description: Optional[str] = None
    
class ProductLadder(UserRegisterBase):
    niche: Optional[str] = None
    problems_list: Optional[str] = None
    target_group_description: Optional[str] = None
    
class CourseStructure(UserRegisterBase):
    product_type: Optional[str] = None
    product_title: Optional[str] = None
    key_promise: Optional[str] = None
    niche: Optional[str] = None
    main_problem: Optional[str] = None
    audience: Optional[str] = None
    current_skills: Optional[str] = None
    target_skills: Optional[str] = None
    
class SubscriptionProductStructure(UserRegisterBase):
    product_title: Optional[str] = None
    key_promise: Optional[str] = None
    niche: Optional[str] = None
    main_problem: Optional[str] = None
    audience: Optional[str] = None
    current_skills: Optional[str] = None
    target_skills: Optional[str] = None
    pillar_1: Optional[str] = None
    pillar_2: Optional[str] = None
    pillar_3: Optional[str] = None
    pillar_4: Optional[str] = None
    general_topic: Optional[str] = None
    
class PackagingProcess(UserRegisterBase):
    course_title: Optional[str] = None
    niche: Optional[str] = None
    main_problem: Optional[str] = None
    target_outcome: Optional[str] = None
    num_stages: Optional[str] = None
    process_name_type: Optional[str] = None
    
class LifeStory(UserRegisterBase):
    starting_point: Optional[str] = None
    problem: Optional[str] = None
    breakthrough: Optional[str] = None
    path: Optional[str] = None
    result: Optional[str] = None
    key_trait: Optional[str] = None
    moral: Optional[str] = None
    
class ExpertActions(UserRegisterBase):
    niche: Optional[str] = None
    target_group: Optional[str] = None
    problems: Optional[str] = None
    outcomes: Optional[str] = None
    
class ExpertActivities(UserRegisterBase):
    niche: Optional[str] = None
    experience_achievements: Optional[str] = None
    methodology_approach: Optional[str] = None
    target_group: Optional[str] = None
    problems: Optional[str] = None
    exposure_forms: Optional[str] = None
    geographical_scope: Optional[str] = None
    languages: Optional[str] = None
    
class CreatingContent(UserRegisterBase):
    platform: Optional[str] = None
    frequency: Optional[str] = None
    niche: Optional[str] = None
    audience: Optional[str] = None
    formats: Optional[str] = None
    categories: Optional[str] = None
    expertise: Optional[str] = None
    problems: Optional[str] = None
    tone: Optional[str] = None
    
class ContentRollsIdeas(UserRegisterBase):
    niche: Optional[str] = None
    audience: Optional[str] = None
    problems: Optional[str] = None
    topics: Optional[str] = None
    offer_type: Optional[str] = None
    offer_title: Optional[str] = None
    reel_types: Optional[str] = None
    tone: Optional[str] = None
    
class ContentRollScript(UserRegisterBase):
    niche: Optional[str] = None
    offer_type: Optional[str] = None
    offer_title: Optional[str] = None
    offer_promise: Optional[str] = None
    offer_link: Optional[str] = None
    audience: Optional[str] = None
    pain_point: Optional[str] = None
    goal: Optional[str] = None
    awareness_level: Optional[str] = None
    reel_topic: Optional[str] = None
    reel_tips: Optional[str] = None
    expertise: Optional[str] = None
    tone: Optional[str] = None
    sales_style: Optional[str] = None
    
class LeadMagnetContent(UserRegisterBase):
    lead_magnet_type: Optional[str] = None
    lead_magnet_title: Optional[str] = None
    topic: Optional[str] = None
    promise: Optional[str] = None
    audience: Optional[str] = None
    problem: Optional[str] = None
    goal: Optional[str] = None
    awareness: Optional[str] = None
    objections: Optional[str] = None
    topics: Optional[str] = None
    unique_approach: Optional[str] = None
    benefits: Optional[str] = None
    includes_tools: Optional[str] = None
    tone: Optional[str] = None
    header_styles: Optional[str] = None
    
class AboutMe(UserRegisterBase):
    name_surname: Optional[str] = None
    specialization: Optional[str] = None
    target_group: Optional[str] = None
    help_with: Optional[str] = None
    years_experience: Optional[str] = None
    main_achievements: Optional[str] = None
    education_certifications: Optional[str] = None
    methodology_system: Optional[str] = None
    niche: Optional[str] = None
    clients_number: Optional[str] = None
    customer_results: Optional[str] = None
    awards_honors: Optional[str] = None
    publications: Optional[str] = None
    speeches_lectures: Optional[str] = None
    media_interviews: Optional[str] = None
    cooperation_forms: Optional[str] = None
    current_clients: Optional[str] = None
    own_projects: Optional[str] = None
    motto_philosophy: Optional[str] = None
    tone: Optional[str] = None
    perspective: Optional[str] = None
    length: Optional[str] = None
    highlight_items: Optional[str] = None
    
class MiniOffer(UserRegisterBase):
    mini_offer_type: Optional[str] = None
    mini_offer_title: Optional[str] = None
    niche: Optional[str] = None
    key_promise: Optional[str] = None
    content_format: Optional[str] = None
    target_group: Optional[str] = None
    pain_point: Optional[str] = None
    key_elements: Optional[str] = None
    unique_value: Optional[str] = None
    benefits: Optional[str] = None
    bonuses: Optional[str] = None
    tone: Optional[str] = None
    sales_style: Optional[str] = None
    

class AboutMeMiniOfferCombined(AboutMe, MiniOffer):
    ...