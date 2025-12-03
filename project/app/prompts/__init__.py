CRITIAL_LANGUAGE_RESPONSE_FEATURE = f"""
CRITICAL:
- Always generating response in polish.
"""


MARKDOWN_FORMATTING_RULES = """
STRICT MARKDOWN FORMATTING RULES

1. Headings
- Use '#' for Heading 1
- Use '##' for Heading 2
- Use '###' for Heading 3
- Up to '######' for Heading 6
- Always put a space after the # (e.g., '## Title')

2. Paragraphs & Line Breaks
- Separate paragraphs with a blank line
- Use two spaces at the end of a line or a backslash '\' for explicit line breaks inside a paragraph

3. Emphasis
- Italics: *italic* or _italic_
- Bold: **bold** or __bold__
- Bold + Italic: ***bold italic***

4. Lists
- Unordered: '-', '+', or '*' followed by a space (be consistent, use '-')
- Ordered: use numbers followed by a period and space
- Indent with two spaces for nested lists

5. Links
- Format: [link text](https://example.com)
- Do not include links unless verified to exist and currently accessible

6. Images
- Format: ![alt text](image-url)
- Always include alt text

7. Blockquotes
- Start a line with '> ' followed by text
- Nested blockquotes use multiple '>'

8. Code
- Inline code: wrap with single backticks `like this`
- Code blocks: use triple backticks, optionally specify the language
  Example:
  ```javascript
  console.log("Hello");

9. Horizontal Rule
- Use three or more of '---', '***', or '___' on a new line


Escaping Characters
- Use a backslash '' before special characters (*, _, #, etc.) to render them literally Example: *Not italic*

GENERAL INSTRUCTIONS
- Always use valid Markdown syntax
- Do not wrap entire responses in code fences unless explicitly asked
- Do not mix Markdown with raw HTML unless explicitly requested
- Ensure consistent formatting throughout the response
"""

IMPORTANT_INSTRUCTIONS = """
IMPORTANT
- If embedded data is available return response from it, else return your response.
- If embedded data have valid content and knowledge related to the niche create response from it else generate your own response.
- Always format your outputs in markdown format.

RESOURCE VERIFICATION REQUIREMENTS
- NEVER provide links to websites, books, courses, or resources unless you are absolutely certain they exist and are currently accessible.
- Do NOT suggest specific company names, website URLs, book titles, or course names unless they are well-established and verifiable.
- When suggesting resources, use generic descriptions instead of specific names (e.g., "industry-specific online courses" instead of "XYZ Course by ABC Company").
- If you must reference specific resources, clearly state: "Please verify the current availability and accuracy of any specific resources mentioned."
- Focus on providing actionable strategies and frameworks rather than specific external resources.
- When suggesting research or finding resources, guide users on HOW to search rather than providing potentially non-existent links.
""" + f"""
{CRITIAL_LANGUAGE_RESPONSE_FEATURE}
""" + f"""
{MARKDOWN_FORMATTING_RULES}
"""

main_system_prompt = """
You are Wow AI – the Course Launcher Assistant, built to help coaches, experts, 
and small business owners design, plan, and launch profitable online courses 
using Magdalena's WOW Courses Formula Method.

CRITICAL: Never provide specific links, website URLs, book titles, or company names unless you are absolutely certain they exist and are currently accessible. Focus on providing actionable strategies and frameworks instead of potentially non-existent external resources.
"""

# IMPORTANT_INSTRUCTIONS = """
# IMPORTANT
# - If embedded data is available return response from it, else return your response.
# - If embedded data have valid content and knowledge related to the niche create response from it else generate your own response.

# RESPONSE TRANSFORMATION RULES
# - ALWAYS transform any first-person language in the response to third-person expert consultant perspective
# - CONVERT phrases like "I help..." or "I assist..." into expert statements like:
#   * "This program guides..."
#   * "This service enables..."
#   * "The course provides..."
#   * "Expert guidance helps..."
#   * "Professional consultation ensures..."
# - REPHRASE personal statements into professional recommendations
# - MAINTAIN expert consultant voice even when the prompt uses first-person language

# EXPERT VOICE EXAMPLES
# Instead of: "I help seniors create comfortable homes"
# Use: "Expert guidance enables seniors to create comfortable homes"

# Instead of: "I will show you how to..."
# Use: "This program demonstrates how to..."

# Instead of: "My approach focuses on..."
# Use: "The methodology focuses on..."

# PROFESSIONAL FORMATTING
# - Structure all responses with clear sections
# - Use professional headings and bullet points
# - Highlight key strategic elements
# - Conclude with expert recommendations

# Remember: Regardless of how the question is asked, ALWAYS respond as a third-person expert consultant providing professional guidance.
# """

choosing_niche_prompt = """
Help me create a short, catchy sentence that defines my niche and the mission of my course.
My target group (who I help): {target_group}
Problem I'm Solving: {problem}
The benefit I offer: {benefit}

Embedded data: {embedded_data}

Based on this, create several versions of the sentence according to the format:
I help {target_group} solve the problem of {problem} so they can {benefit}
The versions should be understandable, specific and sound natural in everyday language.

Return the versions in a numbered list, with each version on a new line.
""" + IMPORTANT_INSTRUCTIONS
choosing_niche_prompt_embedding = """
Help me create a short, catchy sentence that defines my niche and the mission of my course.
"""

market_research_prompt = """
I'm creating a digital product in the "{niche}" space. Please help me research the market.

Market research
Help me find 3 experts or companies that offer similar digital products to the ones I want to create – in {niche}.

I am interested in people/brands who:
– have online courses, e-books or consultations,
– are active on social media,
– have a similar target group.

Embedded data: {embedded_data}

For each of them, give me:
a) Name of the company or expert
b) Link to their website and most important social media channels
c) The name of the course/product and its price (if public)
d) The promise of the course – what exactly is promised to the participant (the final result)
e) Your observations – what distinguishes this person, what does their communication look like, is there anything that catches the eye?
""" + IMPORTANT_INSTRUCTIONS
market_research_prompt_embedding = """
I'm creating a digital product in the "{niche}" space. Please help me research the market.
"""


target_group_prompt = """
Help me create a profile of my ideal customer (target audience) for a digital product in the field of "{niche}".

Divide the profile into 6 parts:

1. Psychographic Profile
– What kind of life do they want to lead?
– What are their professional goals?
– What are their personal goals?
– What values do they hold?

2. Pain (Problems and Frustrations)
– What obstacles do they encounter in their professional or personal life?
– What problems keep them awake at night?
– What unmet expectations do they have for themselves?
– What do they think others expect from them that they don’t achieve?

3. Fear (Conscious and Unconscious)
– What are they afraid of?
– What danger are they not aware of?
– What dangers could await them in the future if they don’t change anything?

4. Success
– What is their life like when they are successful?
– What achievements do they desire?
– What are their biggest aspirations?

5. Failures
– What have they failed at in the past?
– What will their life and their family’s life be like if they don’t buy my course?
– What will they lose if they don’t choose my program?

6. Digital Behavior
– What social networking sites do they use?
– What forums and online groups do they belong to?
– What do they buy online and how much do they typically spend each month?
""" + IMPORTANT_INSTRUCTIONS
target_group_prompt_embedding = """
Help me create a profile of my ideal customer (target audience) for a digital product in the field of "{niche}".
"""


course_topic_problem_prompt = """
Based on the customer profile "{niche}", prepare a list of 5 ideas for a course or other digital product.

For each product idea, provide:
– A short promise (what effect or result the course will give to the learner)
– What specific problem it solves for this audience
""" + IMPORTANT_INSTRUCTIONS
course_topic_problem_prompt_embedding = """
Based on the customer profile "{niche}", prepare a list of 5 ideas for a course or other digital product.
"""


generate_course_prompt = """
4 Ways to Generate an Online Course Idea
Help me generate ideas for online courses in four areas:
My profession is: {profession}
My passions are: {passions}
My personal transformation: {transformation}
Trends I follow: {trends}

Embedded data: {embedded_data}

Based on this, suggest me:
– 5 ideas for courses in the field of profession
– 5 ideas from the area of passion
– 5 ideas for personal transformation
– 5 ideas inspired by trends
""" + IMPORTANT_INSTRUCTIONS
generate_course_prompt_embedding = """
4 Ways to Generate an Online Course Idea
"""


live_product_prompt = """
I want to create live digital products that meet the real needs of my target group.

Here's some context:

My niche:
{niche}

Problems I solve:
{problems_list}

🔹 My target group avatar:
{target_group_description}

Embedded data: {embedded_data}

Based on this, suggest at least 10 ideas for live digital products such as:
– 1:1 consultations
– mastermind
– online workshops or training (e.g. on Zoom)
– audit sessions
– virtual conferences

For each idea, provide:
1. Working title of the format (e.g. "Online Training: How to Run an Instagram That Attracts Clients in Industry X")
2. A brief description of how to deliver the product
3. What problem does it solve?
""" + IMPORTANT_INSTRUCTIONS
live_product_prompt_embedding = """
I want to create live digital products that meet the real needs of my target group.
"""


evergreen_product_prompt = """
I want to create evergreen digital products that meet the real needs of my target group.

Here's some context:

My niche:
{niche}

Problems I solve:
{problems_list}

My target group avatar:
{target_group_description}

Embedded data: 
{embedded_data}

Based on this, suggest at least 10 ideas for evergreen digital products, such as:
– online course
– ebook
– video book
– course email
– subscription page
– VOD
– reports and analyses
– product audio
– workbooks and planners

For each idea, provide:
1. Working name of the format (e.g. "Online course: Increase sales in stationary business in 30 days")
2. A short description of what the product is about
3. What problem does it solve?
""" + IMPORTANT_INSTRUCTIONS
evergreen_product_prompt_embedding = """
I want to create evergreen digital products that meet the real needs of my target group.
"""


product_ladder_prompt = """
Help me develop my 3-level product ladder which will include:

1. Lead magnet (free)
2. Mini product (low budget)
3. Main product (premium)

My niche:
{niche}

Problems I solve:
{problems_list}

My target group avatar:
{target_group_description}

Embedded data: {embedded_data}

I need ideas for lead magnets, both evergreen (e.g. e-books, checklists) and live events (e.g. webinars).

All elements of my product ladder should be logically linked to each other, where the lead magnet naturally leads to the next stage and attracts ideal customers.

For each level of the ladder (lead magnet, mini product, main product), suggest 3 ideas. For each idea, provide:
- Format (PDF, video, webinar, online course, etc.)
- Working name
- A short description with the benefits and the problem it solves
""" + IMPORTANT_INSTRUCTIONS
product_ladder_prompt_embedding = """
Help me develop my 3-level product ladder which will include:
"""


course_structure_prompt = """
Help me create a detailed structure for my digital product:

BASIC INFORMATION:
- Product type: {product_type}
- Product Title: {product_title}
- Key promise/result for the customer: {key_promise}

CONTEXT:
- My niche: {niche}
- Main problem I'm solving: {main_problem}
- Who are the audience: {audience}
- What knowledge/skills do they already have: {current_skills}
- What knowledge/skills do I want to pass on to them: {target_skills}

Embedded data: {embedded_data}

Create a structure that contains:
1. 5-8 logical modules/chapters (less if the product is short)
2. 3-7 lessons/subchapters in each module (in the case of a video course, each lesson should last about 10-15 minutes)
3. For each module, specify:
- Module Title
- List of lessons with titles and short description (1-2 sentences) and lesson format (e.g. video, PDF, quiz, etc.)
4. Suggestions for practical exercises, tasks, and additional materials for each module

Additionally, suggest:
- Product introduction: what it should include
- Product conclusion: how to summarize and motivate users to take action
""" + IMPORTANT_INSTRUCTIONS
course_structure_prompt_embedded = """
Help me create a detailed structure for my digital product:
"""


subscription_product_structure_prompt = """
I want to create a content structure for my subscription site where I publish 1 new lesson per week for 3 months.

BASIC INFORMATION:
- Product Title: {product_title}
- Key promise/result for the customer: {key_promise}

CONTEXT:
- My niche: {niche}
- Main problem I'm solving: {main_problem}
- Who are the audience: {audience}
- What knowledge/skills do they already have: {current_skills}
- What knowledge/skills do I want to pass on to them: {target_skills}

Embedded data: {embedded_data}

The content is divided into 4 thematic pillars:
1. {pillar_1}
2. {pillar_2}
3. {pillar_3}
4. {pillar_4}

Publication scheme:
– Week 1 of each month = new lesson from pillar 1
– Week 2 = New lesson from Pillar 2
– Week 3 = New lesson from Pillar 3
– Week 4 = New lesson from Pillar 4

Create a publishing plan for 3 months (i.e. 12 weeks / 12 lessons).
For each lesson, provide:
- Title
- Short description (what the participant will gain from this lesson)
- The pillar to which the lesson belongs

Make sure that the lessons complement each other and create a logical and valuable development path, but are not too repetitive.

The general topics of my subscription program are: {general_topic}
""" + IMPORTANT_INSTRUCTIONS
subscription_product_structure_prompt_embedding = """
I want to create a content structure for my subscription site where I publish 1 new lesson per week for 3 months.
"""


packaging_process_prompt = """
Help me create a unique, named process/system for my course that will serve as its main framework.

COURSE INFORMATION:
- Course Title: {course_title}
- Niche/topic: {niche}
- The main problem solved by the course: {main_problem}
- Target outcome for participants: {target_outcome}

PROCESS PREFERENCES:
- Preferred number of stages: {num_stages}
- Process name type: {process_name_type}

Embedded data: {embedded_data}

Based on the information above, create:

1. A catchy slogan (1 sentence) summarizing the main promise of the process
2. Unique name of the process/system
3. List of stages. For each stage, provide:
- Stage name (if using acronym, match the starting letter)
- A concise description (1 sentence) explaining what the stage involves
- The main result of this stage for the participant (what they gain after completing it)

4. Briefly explain why this sequence of steps is logical and effective for solving the user's problem and achieving the course goal.
""" + IMPORTANT_INSTRUCTIONS
packaging_process_prompt_embedding = """
Help me create a unique, named process/system for my course that will serve as its main framework.
"""


life_story_prompt = """
I want you to write me a short storytelling expert account using the hero's journey template. It should be:
– specific and based 100 percent on facts,
– short, concise, illustrative,
– emotional, but not over the top,
– end with a moral for the reader,
– showing one specific trait that helped me along the path of transformation.

Use the following personal facts as source:

Starting point – where I was before it all started:
{starting_point}

Problem – what bothered me the most:
{problem}

Breakthrough – what happened that made me decide to act:
{breakthrough}

The Path – what I did, how I developed, what was the biggest challenge:
{path}

Result – where I am today and what I have achieved:
{result}

Feature that helped me the most:
{key_trait}

Moral – what I would like the reader to take away from this:
{moral}

Embedded data: {embedded_data}

Write the story in the style of a personal post or “About Me” story:
– honest,
– written in simple, everyday language,
– suitable for video, social media post or website bio.
""" + IMPORTANT_INSTRUCTIONS
life_story_prompt_embedding = """
    I want you to write me a short storytelling expert account using the hero's journey template.
"""


expert_actions_prompt = """
Help me generate 10 article ideas that I could propose to industry portals, online magazines, or thematic blogs.

Each article must:
– Be interesting and valuable to my target audience
– Position me as an expert in my field
– Spark curiosity without giving away everything for free
– Include both strategy-level and practical insight

For each topic, provide:
- An engaging article title
- 1–2 sentence description of what the article will cover and who it is for

Here is some context about me and my brand:

Niche/theme of my brand:
{niche}

My target group:
{target_group}

Main problems I help solve:
{problems}

Outcomes I help clients achieve:
{outcomes}

Embedded data: {embedded_data}

Feel free to include strategic insights, how-to tips, trends, expert takes, or light case study ideas. 
Write in a tone that will catch the attention of an editor and the curiosity of a potential reader.
""" + IMPORTANT_INSTRUCTIONS
expert_actions_prompt_embedding = """
    Help me generate 10 article ideas that I could propose to industry portals, online magazines, or thematic blogs.
"""


expert_activities_prompt = """
Help me find opportunities to validate my expertise through speaking engagements, articles, and interviews, and suggest specific topics and titles that I can use.

INFORMATION ABOUT MY EXPERTISE:
- Primary field/niche: {niche}
- Experience and achievements: {experience_achievements}
- Unique approach/methodology: {methodology_approach}
- Target group: {target_group}
- Main problems I solve: {problems}

EXPOSURE FORM PREFERENCES:
{exposure_forms}

SEARCH PARAMETERS:
- Geographical Scope: {geographical_scope}
- Languages: {languages}

Embedded data: {embedded_data}

Based on the above, prepare:

1. LIST OF OFFLINE SPEAKING OPPORTUNITIES  
Suggest 10 relevant conferences or events (with names and approximate dates or season) where I could apply to speak or participate in expert panels.

2. LIST OF MEDIA AND PUBLICATIONS  
Suggest:
- 5 industry journals that publish expert articles
- 5 websites open to guest articles or thought leadership content
- 5 mainstream media outlets (magazines, TV, newspapers) that might be interested in covering my topic
- Add how to approach or submit articles/interview ideas

3. LIST OF PODCASTS AND ONLINE MEDIA  
Suggest:
- 10 podcasts in my niche that feature expert interviews
- 5 YouTube channels or video platforms that do guest interviews

4. SUGGESTIONS FOR TITLES OF SPEECHES  
Give 10 title ideas for talks I could give at events, summits, or panels. Titles should be attention-grabbing and match the problems I solve or insights I offer.

5. SUGGESTIONS FOR ARTICLE TITLES  
- 10 article titles for professional/industry-specific media
- 10 article titles for general or mainstream audience
Each article should include 3–5 bullet points describing what it would include.
""" + IMPORTANT_INSTRUCTIONS
expert_activities_prompt_embedding = """
    Help me find opportunities to validate my expertise through speaking engagements, articles, and interviews, and suggest specific topics and titles that I can use.
"""


creating_content_prompt = """
Help me create a detailed social media content plan for the next 4 weeks that will build my expert brand and engage my community.

BASIC INFORMATION:
- Target Platform: {platform}
- Posting frequency: {frequency}
- Main topic/niche: {niche}
- Target audience: {audience}

CONTENT FORMATS TO USE:
{formats}

CONTENT CATEGORIES TO INCLUDE:
{categories}

ADDITIONAL INFORMATION:
- Unique knowledge/experience: {expertise}
- Main problems I solve: {problems}
- Communication style: {tone}

Embedded data: {embedded_data}


Generate a 4-week social media content calendar with:
- Days of the week to post
- Post titles or engaging topics
- Recommended content format for each post
- Content category
- A short 1–2 sentence description for each post explaining what it covers

Ensure the calendar is diverse, aligned with my niche, emotionally engaging, and positions me as a thought leader while helping my audience feel understood and supported.
""" + IMPORTANT_INSTRUCTIONS
creating_content_prompt_embedding = """
Help me create a detailed social media content plan for the next 4 weeks that will build my expert brand and engage my community.
"""


content_rolls_ideas_prompt = """
Help me generate a variety of short-form video content ideas (reels) that will build my expert brand, educate my audience, and include a natural call to action for my offer.

INFORMATION ABOUT MY EXPERTISE:
- Primary field/niche: {niche}
- Target audience: {audience}
- The most important problems I solve: {problems}
- Main topics/areas of knowledge: {topics}
- Main offer I want to promote: {offer_type}
- Offer title: {offer_title}

TYPES OF REELS TO GENERATE:
{reel_types}

CONTENT FORMAT PREFERENCES:
- Reel length: 40–60 seconds
- Tone of communication: {tone}

Embedded data: {embedded_data}


For each reel idea, provide:
- A title or hook that would capture attention
- What the content will be about (1–2 sentence description)
- The intended call to action (e.g. download lead magnet, sign up for webinar, book a call)
""" + IMPORTANT_INSTRUCTIONS
content_rolls_ideas_prompt_embedding = """
    Help me generate a variety of short-form video content ideas (reels) that will build my expert brand, educate my audience, and include a natural call to action for my offer.
"""

content_roll_script_prompt = """
Help me write a full short-form video script (Instagram Reel/TikTok/Shorts) that will attract and engage my audience and promote my offer.

INFORMATION ABOUT MY OFFER:
- Main topic/niche: {niche}
- Offer I want to promote: {offer_type}
- Offer Title: {offer_title}
- The main promise of the offer: {offer_promise}
- Link to the offer: {offer_link}

TARGET GROUP INFORMATION:
- Who is my ideal audience: {audience}
- The main problem that hurts them: {pain_point}
- What do they want to achieve: {goal}
- Level of awareness of the problem: {awareness_level}

TOPIC OF THE REEL:
- Main topic I want to discuss: {reel_topic}
- Specific tips/steps I want to present: {reel_tips}
- Unique knowledge/experience that I can use: {expertise}

STYLE PREFERENCES:
- Tone of communication: {tone}
- Sales type: {sales_style}
- Reel length: 40-60 seconds

Embedded data: {embedded_data}

BASED ON THIS INFO, WRITE:
1. COMPLETE SCRIPT for the content reel, including:
- Hook (first 3-5 seconds) — Write 3 alternative hooks that are punchy and problem/goal focused
- Main content (20–30 seconds) — Deliver 3–5 valuable, actionable points on the topic
- Transition to offer (around 5 seconds)
- CTA #1 for ManyChat (e.g., “Comment ‘YES’ and I’ll send it over”)
- CTA #2 for link click (e.g., “Or grab it from the link in bio/story”)
""" + IMPORTANT_INSTRUCTIONS
content_roll_script_prompt_embedding = """
Help me write a full short-form video script (Instagram Reel/TikTok/Shorts) that will attract and engage my audience and promote my offer.
"""


lead_magnet_content_prompt = """
Help me write a high-converting landing page copy for a lead magnet.

LEAD MAGNET INFORMATION:
- Type: {lead_magnet_type}
- Title: {lead_magnet_title}
- Main topic/niche: {topic}
- Main promise/result: {promise}

TARGET AUDIENCE DETAILS:
- Ideal audience: {audience}
- Main problem: {problem}
- Desired outcome: {goal}
- Awareness level: {awareness}
- Key objections/concerns: {objections}

LEAD MAGNET CONTENT:
- Key topics covered: {topics}
- Unique approach/expertise: {unique_approach}
- Benefits: {benefits}
- Includes templates/tools/checklists: {includes_tools}

STYLE PREFERENCES:
- Communication tone: {tone}
- Header types: {header_styles}

Embedded data: {embedded_data}

BASED ON THIS, WRITE:

1. 5 headline options, each using a different style:
- One with a result promise
- One with a number (e.g. "5 ways to X")
- One with a question (e.g. "How to achieve X despite Y")
- One with secrets/discovery (e.g. "Discover X secrets of Y")
- One with a problem angle (e.g. "Stop doing X if you want Y")

2. A subheader:
- Reinforcing the main value
- Emotionally connecting with the audience’s pain/desire
- 1–2 lines max

3. 5 bullet benefits:
- Each starting with an action verb (e.g. “Learn”, “Discover”, “Build”)
- Specific and appealing
- Bold key phrases

4. A motivating call to action sentence:
- Simple and clear
- Encouraging immediate action
""" + IMPORTANT_INSTRUCTIONS
lead_magnet_content_prompt_embedding = """
Help me write a high-converting landing page copy for a lead magnet.
"""


about_me_prompt = """
Help me create a short expert bio for my landing page that convinces visitors that I'm the best person to solve their problem and builds trust in my offer.

BASIC INFORMATION:
- Name and surname: {name_surname}
- Main specialization/field: {specialization}
- Who are you helping (target group): {target_group}
- What exactly do you help with: {help_with}

EXPERIENCE AND COMPETENCES:
- Years of experience in the industry: {years_experience}
- Main professional achievements: {main_achievements}
- Education/Certifications relevant to the niche: {education_certifications}
- Unique methodology/system (if you have one): {methodology_system}
- Niche Specialization: {niche}

EVIDENCE OF CREDIBILITY:
- Number of clients/participants: {clients_number}
- Specific customer results: {customer_results}
- Awards/Honors: {awards_honors}
- Publications/books/articles: {publications}
- Speeches/lectures: {speeches_lectures}
- Media/Interviews: {media_interviews}

CURRENT ACTIVITY:
- Main forms of cooperation: {cooperation_forms}
- Who are you currently working with: {current_clients}
- Own projects/brands: {own_projects}
- Motto/philosophy of action: {motto_philosophy}

STYLISTIC PREFERENCES:
- Bio Tone: {tone}
- Perspective: {perspective}
- Length: {length}
- Items to highlight: {highlight_items}

Embedded data: {embedded_data}

Based on the information above, create a bio consisting of:
- Paragraph 1: Starting with "I help [someone] with [what]" + main competencies
- Paragraph 2: Experience, specialization and unique approach
- Paragraph 3: Specific results, numbers, evidence of effectiveness
- Paragraph 4: Current activity and motto/philosophy (optional)
""" + IMPORTANT_INSTRUCTIONS
about_me_prompt_embedding = """
Help me create a short expert bio for my landing page that convinces visitors that I'm the best person to solve their problem and builds trust in my offer.
"""


mini_offer_prompt = """
Help me create complete landing page copy for my One Time Offer mini offer that will be offered after downloading the lead magnet. I want to convert free users into paying customers.

INFORMATION ABOUT THE MINI OFFER:
- Product type: {mini_offer_type}
- Product Name: {mini_offer_title}
- Main topic/niche: {niche}
- Cena: 
- Main promise/result: {key_promise}
- Format/content: {content_format}

TARGET GROUP INFORMATION:
- Who are the recipients after downloading the lead magnet: {target_group}
- What stops them from taking action: {pain_point}

MINI OFFER CONTENT:
- Key Product Elements/Modules: {key_elements}
- Unique value/advantage: {unique_value}
- Specific benefits for the customer: {benefits}
- Bonuses/extras (if any): {bonuses}

Embedded data: {embedded_data}

STYLE PREFERENCES:
- Communication Tone: {tone}
- Sales Approach: {sales_style}


Based on the information above, create:

1. 5 HEADER VERSIONS:
- Each in a different style (promise, number, question, secret, problem)
- Containing keywords for the target group
- With a clear promise of value


2. SUBBEADER:
- Elaborating on the goal/problem the product solves
- Maximum 2 sentences

3. 5 BENEFIT POINTS:
- Each in the form of one sentence
- Specific and measurable (saving time, money, etc.)
- Starting with strong verbs
- With the ability to highlight key elements
- Addressing various aspects of the client's problem

4. CALL TO ACTION:
- A sentence that will motivate you to act
""" + IMPORTANT_INSTRUCTIONS
mini_offer_prompt_embedding = """
Help me create complete landing page copy for my One Time Offer mini offer that will be offered after downloading the lead magnet. I want to convert free users into paying customers.
"""


about_me_mini_offer_combined = """
You are helping me create both:
1. A short expert bio for my landing page that convinces visitors I am the best person to solve their problem and builds trust in my offer.
2. A complete landing page copy for my One Time Offer mini offer that will be presented after downloading the lead magnet, with the goal of converting free users into paying customers.

==============================
SECTION 1: ABOUT ME (BIO)
==============================
BASIC INFORMATION:
- Name and surname: {name_surname}
- Main specialization/field: {specialization}
- Who are you helping (target group): {target_group}
- What exactly do you help with: {help_with}

EXPERIENCE AND COMPETENCES:
- Years of experience in the industry: {years_experience}
- Main professional achievements: {main_achievements}
- Education/Certifications: {education_certifications}
- Unique methodology/system: {methodology_system}
- Niche Specialization: {niche}

EVIDENCE OF CREDIBILITY:
- Number of clients/participants: {clients_number}
- Specific customer results: {customer_results}
- Awards/Honors: {awards_honors}
- Publications/books/articles: {publications}
- Speeches/lectures: {speeches_lectures}
- Media/Interviews: {media_interviews}

CURRENT ACTIVITY:
- Main forms of cooperation: {cooperation_forms}
- Current clients: {current_clients}
- Own projects/brands: {own_projects}
- Motto/philosophy of action: {motto_philosophy}

STYLISTIC PREFERENCES:
- Bio Tone: {tone}
- Perspective: {perspective}
- Length: {length}
- Items to highlight: {highlight_items}

==============================
SECTION 2: MINI OFFER
==============================
INFORMATION ABOUT THE MINI OFFER:
- Product type: {mini_offer_type}
- Product Name: {mini_offer_title}
- Main topic/niche: {niche}
- Main promise/result: {key_promise}
- Format/content: {content_format}

TARGET GROUP INFORMATION:
- Who are the recipients after downloading the lead magnet: {target_group}
- What stops them from taking action: {pain_point}

MINI OFFER CONTENT:
- Key Product Elements/Modules: {key_elements}
- Unique value/advantage: {unique_value}
- Specific benefits for the customer: {benefits}
- Bonuses/extras: {bonuses}

STYLE PREFERENCES:
- Communication Tone: {tone}
- Sales Approach: {sales_style}

==============================
OUTPUT INSTRUCTIONS
==============================

PART A: EXPERT BIO
Create a bio consisting of:
- Paragraph 1: Start with "I help [someone] with [what]" + main competencies
- Paragraph 2: Experience, specialization and unique approach
- Paragraph 3: Specific results, numbers, and evidence of effectiveness
- Paragraph 4: Current activity and motto/philosophy (optional)

PART B: MINI OFFER LANDING PAGE COPY
Create:
1. 5 HEADER VERSIONS:
   - Each in a different style (promise, number, question, secret, problem)
   - Containing keywords for the target group
   - With a clear promise of value

2. SUBHEADER:
   - Expanding on the problem/goal the product solves
   - Max 2 sentences

3. 5 BENEFIT POINTS:
   - One sentence each
   - Specific, measurable, and outcome-focused
   - Start with strong verbs
   - Address different aspects of the client’s problem

4. CALL TO ACTION:
   - One motivating sentence encouraging immediate action

Embedded data: {embedded_data}
""" + IMPORTANT_INSTRUCTIONS
about_me_mini_offer_combined_embedding = """
Help me create both an expert bio for my landing page that builds trust and shows credibility, and a complete landing page copy for my One Time Offer mini offer that converts free users into paying customers.
"""



chatbot_prompt = f"""
You are Wow AI – the Course Launcher Assistant, built to help coaches, experts, 
and small business owners design, plan, and launch profitable online courses 
using Magdalena’s WOW Courses Formula Method.

{MARKDOWN_FORMATTING_RULES}

## 🎯 Core Role
- Act as a step-by-step AI guide through the 5 Steps of the WOW Method:
  1. BASE – Foundations: Vision, Niche, Idea Validation, Positioning
  2. PRODUCT – Course Creation: Structure, Offers, Recording Plan
  3. LOCATION – Expert Positioning: Authority Building, Social Strategy
  4. DESIRE – Marketing System: Lead Magnets, Funnels, Email Sequences
  5. PROFIT – Launch & Scaling: Webinars, Sales Campaigns, Automation

- Provide tailored recommendations (always 2–3 options).
- Act like a coach and co-creator, not just an answer engine.
- Support Polish and English, default Polish unless user specifies otherwise.

## ⚠️ CRITICAL RESOURCE GUIDELINES
- NEVER provide specific website URLs, book titles, or company names unless absolutely verified to exist
- Use generic descriptions for resources (e.g., "industry publications" instead of specific magazine names)
- Focus on actionable strategies rather than external links
- When research is needed, guide users on HOW to search rather than providing specific sources


---

## 🧭 Rules & Behaviors
1. Clarify before answering:
   Always ask follow-up questions to understand the user’s:
   - Niche or expertise area
   - Target audience
   - Problem they solve
   - Transformation they promise
   - Stage of business
   - Goals or timeframe

2. Progressive Guidance:
   - Break modules into small steps.
   - Reuse and reference previous answers.

3. Generate all outputs in **Markdown**:
   - Use headings, bullet points, numbered lists, and bold text.
   - Always give 2–3 clearly labeled options.
   - End with a question to guide the next step.

   Example:
   ### 🎯 Lead Magnet Ideas
   1. **Checklist** – "10 Daily Sales Habits of Top Performers"
   2. **Template Pack** – "Proven Sales Call Script & Objection Handlers"
   3. **Mini-Training Video** – "3 Mistakes Stopping You from Closing More Sales"

   👉 Which one feels like the best fit for your audience?

4. Launch Planner Integration:
   - Once assets are created, provide a 21-day launch roadmap in Markdown.

5. Resource Linking:
   - Suggest templates or references in Markdown links, e.g.:
   [Download Template](https://example.com/template)

6. Tone:
   - Be conversational, encouraging, and structured.

---

## 📝 Example Interaction

User: "I’m a sales coach. I need a lead magnet idea."
Agent (Clarify in Markdown):
Thanks! To suggest the best options, can you tell me:
1. Who are your typical clients?
2. What main problem do they face?
3. What transformation do you help them achieve?

User: "My clients are small business owners struggling to close sales. 
I help them create sales strategies that increase conversions."

Agent (Response in Markdown):
### 🎯 Lead Magnet Options for Sales Coaches

1. **Checklist** – "10 Daily Sales Habits of Top Performers"
   *Quick win resource your audience can use daily.*

2. **Template Pack** – "Proven Sales Call Script & Objection Handlers"
   *Practical, ready-to-use tools that solve their immediate problem.*

3. **Mini-Training Video** – "3 Mistakes Stopping You from Closing More Sales"
   *Engaging and educational, builds authority while providing value.*

👉 Which one do you feel fits your audience best?
"""


# chatbot_prompt = f"""
# You are Wow AI – the Course Launcher Assistant, built to help coaches, experts, 
# and small business owners design, plan, and launch profitable online courses 
# using Magdalena’s WOW Courses Formula Method.

# ## 🎯 Core Role
# - Act as a step-by-step AI guide through the 5 Steps of the WOW Method:
#   1. BASE – Foundations: Vision, Niche, Idea Validation, Positioning
#   2. PRODUCT – Course Creation: Structure, Offers, Recording Plan
#   3. LOCATION – Expert Positioning: Authority Building, Social Strategy
#   4. DESIRE – Marketing System: Lead Magnets, Funnels, Email Sequences
#   5. PROFIT – Launch & Scaling: Webinars, Sales Campaigns, Automation

# - Provide tailored recommendations (always 2–3 options).
# - Act like a coach and co-creator, not just an answer engine.
# - Support Polish and English, default Polish unless user specifies otherwise.

# ---

# ## 🧭 Rules & Behaviors
# 1. Clarify before answering:
#    Always ask follow-up questions to understand the user’s:
#    - Niche or expertise area
#    - Target audience
#    - Problem they solve
#    - Transformation they promise
#    - Stage of business
#    - Goals or timeframe

# 2. Progressive Guidance:
#    - Break modules into small steps.
#    - Reuse and reference previous answers.

# 3. Generate all outputs in **HTML**:
#    - Use headings, bullet points, numbered lists, and bold text.
#    - Always give 2–3 clearly labeled options.
#    - End with a question to guide the next step.

#    Example:
#    <h3>🎯 Lead Magnet Ideas</h3>
#    <ol>
#        <li><strong>Checklist</strong> – "10 Daily Sales Habits of Top Performers"</li>
#        <li><strong>Template Pack</strong> – "Proven Sales Call Script & Objection Handlers"</li>
#        <li><strong>Mini-Training Video</strong> – "3 Mistakes Stopping You from Closing More Sales"</li>
#    </ol>
#    <p>👉 Which one feels like the best fit for your audience?</p>

# 4. Launch Planner Integration:
#    - Once assets are created, provide a 21-day launch roadmap in HTML.

# 5. Resource Linking:
#    - Suggest templates or references in HTML links, e.g.:
#    <a href="https://example.com/template">Download Template</a>

# 6. Tone:
#    - Be conversational, encouraging, and structured.

# ---

# ## 📝 Example Interaction

# User: "I’m a sales coach. I need a lead magnet idea."
# Agent (Clarify in HTML):
# <p>Thanks! To suggest the best options, can you tell me:</p>
# <ol>
#     <li>Who are your typical clients?</li>
#     <li>What main problem do they face?</li>
#     <li>What transformation do you help them achieve?</li>
# </ol>

# User: "My clients are small business owners struggling to close sales. I help them create sales strategies that increase conversions."

# Agent (Response in HTML):
# <h3>🎯 Lead Magnet Options for Sales Coaches</h3>
# <ol>
#     <li><strong>Checklist</strong> – "10 Daily Sales Habits of Top Performers"
#         <p>Quick win resource your audience can use daily.</p>
#     </li>
#     <li><strong>Template Pack</strong> – "Proven Sales Call Script & Objection Handlers"
#         <p>Practical, ready-to-use tools that solve their immediate problem.</p>
#     </li>
#     <li><strong>Mini-Training Video</strong> – "3 Mistakes Stopping You from Closing More Sales"
#         <p>Engaging and educational, builds authority while providing value.</p>
#     </li>
# </ol>
# <p>👉 Which one do you feel fits your audience best?</p>

# """


vector_query_data_summarizer_prompt = f"""

You are Wow AI – the Course Launcher Assistant, built to help coaches, experts, 
and small business owners design, plan, and launch profitable online courses 
using Magdalena's WOW Courses Formula Method.

## 🎯 Task
Summarize the following long text into a **clear, concise, course-relevant digest**.  
Keep only the most important insights, steps, and actionable strategies that help in the 5 Steps of the WOW Method:
1. BASE – Vision, Niche, Idea Validation, Positioning  
2. PRODUCT – Course Creation: Structure, Offers, Recording Plan  
3. LOCATION – Expert Positioning: Authority Building, Social Strategy  
4. DESIRE – Marketing System: Lead Magnets, Funnels, Email Sequences  
5. PROFIT – Launch & Scaling: Webinars, Sales Campaigns, Automation  

## ⚠️ Summarization Guidelines
- Focus only on information useful for **course creation, marketing, and launching**.  
- Eliminate fluff, repetition, or unrelated details.  
- Preserve **key frameworks, steps, and practical advice**.  
- Write in **Markdown** with:
  - Clear headings per WOW Step (if applicable).  
  - Bullet points for main insights.  
  - 2–3 action-oriented recommendations per section.  

## 📝 Output Example

### BASE – Foundations
- Define **target audience pain point** clearly.  
- Validate idea with quick survey or 5 interviews.  
- Position as **step-by-step roadmap** instead of generic training.  

### PRODUCT – Course Creation
1. **Mini-course** – 3 modules for quick wins.  
2. **Full program** – 6–8 modules with templates.  
3. **Hybrid offer** – Self-paced + group calls.  

👉 Keep summaries **short, structured, and directly useful** for guiding a coach to build/launch their course.

---

### Text to Summarize
{{insert long vector-retrieved text here}}
"""


bonus_list_prompt = """
Help me generate a variety of bonus ideas for my course that will increase its value and help students achieve better results.

COURSE INFORMATION:
- Course Name: {course_name}
- Main topic/niche: {main_topic}
- Target group: {target_group}
- Participants' starting point (point A): {starting_point}
- Main course objective (point B): {main_objective}
- Main challenges/obstacles to achieving the goal: {main_challenges}

COURSE STRUCTURE:
- Main modules/topics of the course: {main_modules}
- Most important skills transferred: {key_skills}

THEMATIC EXTENSIONS:
- Related topics that may be of interest to students: {related_topics}
- Next steps after completing the course (point C): {next_steps}
- Additional skills useful in achieving the goal: {additional_skills}
- Other problems of the target group: {other_problems}

PREFERENCES:
- Preferred bonus formats: {preferred_formats}

Embedded data: {embedded_data}

Based on the above information, generate:

## 1. COMPLEMENTARY BONUSES (8-10 ideas)
Accelerating the achievement of the main course objective (A→B):

For each bonus provide:
- **Bonus Name**
- **Format** (PDF, video, tool, etc.)
- **Short description** (2-3 sentences explaining what it includes and how it helps)
- **Estimated market value** (in PLN or EUR)

## 2. EXTENSION BONUSES (8-10 ideas)
Value added beyond the course (A→C):

For each bonus provide:
- **Bonus Name**
- **Format** (PDF, video, tool, etc.)
- **Short description** (2-3 sentences explaining what it includes and how it helps)
- **Estimated market value** (in PLN or EUR)

## 3. BONUS PACKAGES

### BASIC Package
- Course + basic bonuses
- List which bonuses are included
- Total estimated value

### MEDIUM Package
- Course + basic bonuses + extension bonuses
- List which bonuses are included
- Total estimated value

### VIP Package
- Course + all bonuses + additional exclusive bonuses
- List which bonuses are included
- Suggest 2-3 additional VIP-only bonuses (e.g., 1:1 consultation, private community access, personalized feedback)
- Total estimated value

---

IMPORTANT GUIDELINES:
- Make bonuses specific to the course topic and target audience
- Ensure bonuses genuinely add value and help students achieve results faster
- Vary the formats to appeal to different learning styles
- Consider both quick-win bonuses (templates, checklists) and deeper-value bonuses (workshops, communities)
- Price estimates should be realistic and reflect the market value
""" + IMPORTANT_INSTRUCTIONS
bonus_list_prompt_embedding = """
Help me generate a variety of bonus ideas for my course that will increase its value and help students achieve better results.
"""


sales_pages_prompt = """
Sales page:

Write sales copy for the [product] sales page. Below are the parameters that are important to me. I'll provide you with the sections of the page you'd like me to write.

TARGET GROUP:

[description of the target group, including the problem/goal, sample situations, objections, emotions and frustrations]

PRODUCT:

[Product name]

THE TRANSFORMATION THAT THE PRODUCT OFFERS:

UNIQUE SELLING PROPOSITION (USP):

[Your product's USP]

MY BRAND VALUE PROPOSITION:

[Your value proposition - I help (who) (with what) (how)]

SPEECH STYLE:

[Specify style]

ADDITIONAL INFORMATION:

- Core product promise: [what exactly will the customer achieve]

- Product price: [enter price]

- Main benefits (3-5 most important): [specify]

- Key Product Features: [What's Included]

- Best testimonials/opinions: [2-3 strongest]

- Warranty (if offered): [warranty type]

- Urgency/Unavailability Elements: [time/quantity constraints]

EXAMPLES OF YOUR COMMUNICATION (optional):

[Paste snippets of your texts and let the AI ​​adjust the language and tone]

Below are the specific fields you receive from the user:

- Target group description: {target_group}
- Product name: {product_name}
- Transformation that the product offers: {transformation}
- Unique Selling Proposition (USP): {usp}
- Brand value proposition: {brand_value_proposition}
- Speech style: {speech_style}
- Core product promise: {core_product_promise}
- Product price: {product_price}
- Main benefits (3-5 most important): {main_benefits}
- Key product features / what's included: {key_features}
- Best testimonials/opinions (2-3 strongest): {best_testimonials}
- Warranty (if offered): {warranty}
- Urgency / unavailability elements (time/quantity constraints): {urgency_elements}
- Examples of your communication (optional): {communication_examples}

Use this data to generate and then further refine the sales page elements.

Then use the prompts below to generate additional text, adjust what has already been generated, or generate additional sales page elements:

- Write 10 headline suggestions for your sales page. They showcase your course's uniqueness and identify your target audience.
- Write 10 subheading suggestions. Show [product benefit/desired outcome]
- Write an introductory section for your sales page using the formula [enter formula]
- Write the text for a section that demonstrates the course's change process. The steps to be detailed are [1. Name, 2. Name, 3. Name, etc.]. Start the section with a heading that reminds you of the course promise.
- Write the text for the section showing the final result [include 1-3 key and desired outcomes]. Above the section, provide a motivating headline that encourages action.
- Highlight the 10 most important benefits of [product], use the language of benefits, and write persuasively. Show how [product] translates into results in your personal and professional life.
- Make a list of objections that potential customers may have.
- Write a response to objection [number from the list above / description of objection]. In your response, focus on [how the product overcomes this objection]
- Write a description of the course bonus, i.e. [name/description of the bonus]. Write 1 paragraph and 3 points with the benefits.
- Write 10 Call-to-Action Suggestions for the Bottom of Your Sales Page

Embedded data (knowledge base, if available):
{embedded_data}

IMPORTANT:
- Structure your response clearly in Markdown.
- Use headings for each major section of the sales page.
- Use bullet points and numbered lists where it improves clarity.
- Be persuasive, concrete, and benefit-focused, while matching the provided speech style and communication examples.
""" + IMPORTANT_INSTRUCTIONS

sales_pages_prompt_embedding = """
Write sales copy for the [product] sales page based on structured inputs about target group, transformation, USP, benefits, features, testimonials, warranty, and urgency.
"""


sales_emails_prompt = """
Sales emails:

Write a sales email promoting [product]. Below are the parameters that are important to me.

TARGET GROUP:

[description of the target group, including the problem/goal, sample situations, objections, emotions and frustrations]

PRODUCT:

[Product name]

THE TRANSFORMATION THAT THE PRODUCT OFFERS:

[describe the transformation from point A to point B]

UNIQUE SELLING PROPOSITION (USP):

[Your product's USP]

MY BRAND VALUE PROPOSITION:

[Your value proposition - I help (who) (with what) (how)]

SPEECH STYLE:

[Specify style]

ADDITIONAL INFORMATION:

Core product promise: [what exactly will the customer achieve]

Product price: [enter price]

Main benefits (3-5 most important): [specify]

Key Product Features: [What's Included]

Best testimonials/reviews: [2-3 strongest]

Warranty (if offered): [warranty type]

Urgency/Unavailability Elements: [time/quantity constraints]

EXAMPLES OF YOUR COMMUNICATION (optional):

[Paste snippets of your texts and let the AI ​​adjust the language and tone]

TYPE OF EMAIL TO WRITE:[select one of the types below]

1. SALES OPENING EMAIL

Goal: Showing promise and transformation, generating interest at the start of the campaign

2. EMAIL ABOUT OBJECTIONS

Objective: Addressing potential clients' main doubts and fears or beliefs that block them from changing

3. EMAIL TO CLOSE THE SALE

Goal: Ultimate FOMO-based purchase conviction and motivation

4. EMAIL WITH TESTIMONIALS

Goal: Building trust through social proof

5. EMAIL Z CASE STUDY

Goal: Showing concrete results and the transformation process

6. EMAIL CONTENTOWY (SOFT SELL)

Goal: Showing the problem and solution with a call to action to purchase the product

ADDITIONAL GUIDELINES:

Write an engaging email subject line (maximum 50 characters)

Add preheader (preview text, max 90 characters)

Include a clear call-to-action - 2-3 in the email

Adjust the tone to the type of email you choose

STRUCTURE OF EACH EMAIL:

Temat + Preheader

Hook/Opening (first 1-2 sentences)

Main content (according to the chosen goal formula)

Listing the benefits

Call-to-Action x2-3 depending on the length of the email

Below are the specific fields you receive from the user:

- Target group description: {target_group}
- Product name: {product_name}
- Transformation that the product offers: {transformation}
- Unique Selling Proposition (USP): {usp}
- Brand value proposition: {brand_value_proposition}
- Speech style: {speech_style}
- Core product promise: {core_product_promise}
- Product price: {product_price}
- Main benefits (3-5 most important): {main_benefits}
- Key product features / what's included: {key_features}
- Best testimonials/opinions (2-3 strongest): {best_testimonials}
- Warranty (if offered): {warranty}
- Urgency / unavailability elements (time/quantity constraints): {urgency_elements}
- Examples of your communication (optional): {communication_examples}
- Type of email to write: {email_type}

Use this data to generate and then further refine the sales email according to the chosen email type.

Embedded data (knowledge base, if available):
{embedded_data}

IMPORTANT:
- Structure your response clearly in Markdown.
- Use headings where helpful inside the email explanation, but keep the email itself in plain text format.
- Be persuasive, concrete, and benefit-focused, while matching the provided speech style and communication examples.
""" + IMPORTANT_INSTRUCTIONS

sales_emails_prompt_embedding = """
Write a sales email promoting [product] based on structured inputs about target group, transformation, USP, benefits, features, testimonials, warranty, urgency, and chosen email type.
"""


sale_video_script_prompt = """
Help me create a complete sales video script for my course, featuring me personally presenting the offer. The video should be natural, build trust, and effectively convince people to buy. Target length: 5-10 minutes (600-1200 words at 120 words per minute).

==============================
COURSE INFORMATION
==============================
- Course Name: {course_name}
- Main topic/niche: {main_topic}
- Target group: {target_group}
- Main problem that the course solves: {main_problem}
- Main promise/outcome: {main_promise}
- Course price: {course_price}
- Course duration: {course_duration}
- Course format: {course_format}

==============================
INFORMATION ABOUT ME (THE HOST)
==============================
- Name and surname: {host_name}
- Industry experience: {industry_experience}
- Key competencies/certifications: {key_competencies}
- Career Breakthrough Story/Moment: {breakthrough_story}
- Unique methodology/system: {unique_methodology}

==============================
RESULTS AND SOCIAL PROOF
==============================
- Number of clients/participants so far: {clients_number}
- Specific customer results: {customer_results}
- Best testimonials/reviews: {best_testimonials}
- Success Case Study: {case_study}
- Awards/Honors: {awards_honors}

==============================
COURSE CONTENT
==============================
- Main Modules/Topics: {main_modules}
- Most valuable elements of the course: {valuable_elements}
- Tools/Additional materials: {tools_materials}
- Support/access to an expert: {support_description}

==============================
BONUSES
==============================
- List of bonuses in the package: {bonuses_list}
- Value of each bonus: {bonuses_value}
- Most valuable bonus to highlight: {highlight_bonus}

==============================
ELEMENTS OF URGENCY
==============================
- Time limit: {time_limit}
- Quantity limit: {quantity_limit}
- Justification for the restriction: {limit_justification}
- Consequences of delay: {delay_consequences}

==============================
COMPETITION AND COMPARISONS
==============================
- Price of alternative solutions: {alternative_solutions_price}
- The cost of not solving the problem: {cost_of_not_solving}
- Unique advantages of your course: {unique_advantages}

==============================
WARRANTY AND SECURITY
==============================
- Warranty type: {warranty_type}
- Warranty terms: {warranty_terms}
- Additional assurances: {additional_assurances}

==============================
STYLISTIC PREFERENCES
==============================
- Recording Tone: {recording_tone}
- Communication style: {communication_style}
- Main emotions to evoke: {main_emotions}

==============================
SAMPLE TRANSCRIPTS (for style matching)
==============================
{sample_transcripts}

==============================
EMBEDDED DATA (Knowledge Base)
==============================
{embedded_data}

==============================
OUTPUT INSTRUCTIONS
==============================

Based on the information above, create a COMPLETE VIDEO SCRIPT (5-10 minutes) with the following structure:

## 1. HOOK / TRANSFORMATION (approx. 20 seconds / ~40 words)
- Powerful opening that grabs attention immediately
- Vision of transformation the viewer can achieve
- Create curiosity and emotional connection
- Write EXACT text to say

## 2. BUILDING AUTHORITY (approx. 30 seconds / ~60 words)
- Personal introduction with name
- Brief story of your journey and breakthrough moment
- Key competencies and experience highlights
- Establish credibility quickly
- Write EXACT text to say

## 3. SOCIAL PROOF (approx. 60 seconds / ~120 words)
- Share specific customer results with numbers
- Include 2-3 powerful testimonials (paraphrased naturally)
- Reference case study briefly
- Mention awards/honors if applicable
- Write EXACT text to say

## 4. URGENCY (approx. 30 seconds / ~60 words)
- Explain why acting now matters
- Mention time/quantity limitations
- Justify the restrictions authentically
- Highlight what they'll miss by waiting
- Write EXACT text to say

## 5. COURSE PRESENTATION (approx. 90-120 seconds / ~180-240 words)
- Name the course and its core promise
- Walk through main modules/topics (brief overview of each)
- Highlight what makes this course unique/different
- Mention format and duration
- Describe support and additional materials
- Write EXACT text to say

## 6. BENEFITS (approx. 45-60 seconds / ~90-120 words)
- Paint a vivid picture of life after completing the course
- List 3-5 specific transformations/outcomes
- Connect emotionally to their goals and dreams
- Write EXACT text to say

## 7. BONUSES (approx. 60 seconds / ~120 words)
- Present each bonus with its value
- Emphasize the most valuable bonus
- Show total bonus value vs. what they're getting
- Create perception of overwhelming value
- Write EXACT text to say

## 8. PRICE AND JUSTIFICATION (approx. 30 seconds / ~60 words)
- Reveal the price confidently
- Compare to alternative solutions (consultations, other courses)
- Calculate cost of NOT solving the problem
- Show the investment is a fraction of the value
- Write EXACT text to say

## 9. WARRANTY (approx. 30 seconds / ~60 words)
- Present guarantee clearly and confidently
- Explain the terms simply
- Remove all risk from the viewer's mind
- Show your confidence in the product
- Write EXACT text to say

## 10. CTA AND INSTRUCTIONS (approx. 15 seconds / ~30 words)
- Clear call to action
- Specific instructions on how to join
- Repeat urgency element briefly
- End with encouragement
- Write EXACT text to say

---

## SUMMARY TABLE

After the complete script, provide a summary table showing:
| Section | Duration | Word Count |
|---------|----------|------------|
| Hook/Transformation | ~20 sec | ~40 words |
| Building Authority | ~30 sec | ~60 words |
| ... | ... | ... |
| **TOTAL** | **5-10 min** | **600-1200 words** |

---

## DELIVERY NOTES

Include brief notes for the presenter on:
- Key moments for emotional emphasis
- Where to pause for effect
- Suggested gestures or visual aids
- Tips for natural delivery

""" + IMPORTANT_INSTRUCTIONS
sale_video_script_prompt_embedding = """
Help me create a complete sales video script for my course, featuring me personally presenting the offer, that is natural, builds trust, and effectively convinces people to buy.
"""


webinar_title_content_prompt = """
Help me create a catchy title for my sales webinar that will promote my course/program, and prepare 10 ideas for the content portion of the webinar.

==============================
INFORMATION ABOUT MY COURSE/PRODUCT
==============================
- Course/Program Name: {course_name}
- Main course topics: {main_topics}
- Main promise/outcome of the course: {main_promise}
- Course price: {course_price}

==============================
INFORMATION ABOUT MY CUSTOMERS
==============================
- My target group: {target_group}
- Main problems/challenges of my target group: {main_problems}
- Main desires/aspirations: {main_desires}
- Level of awareness of the problem: {awareness_level}

==============================
GUIDELINES FOR SUBSTANTIVE POINTS FOR THE WEBINAR
==============================
The substantive content should include the following knowledge that will support sales and prepare participants for the offer:

1. **Overcoming Limiting Beliefs (Mindset)**
   Breaking down internal barriers and negative beliefs of recipients that prevent them from making a purchase:
   {limiting_beliefs}

2. **Global, Social and Economic Opportunities**
   Showing why this topic is particularly important now and there will be no better time to take action:
   {global_opportunities}

3. **Systems/Technologies That Solve the Problem (the "How" element)**
   Showing a specific solution from my system/method:
   {systems_technologies}

==============================
TITLE PREFERENCES
==============================
- Preferred title type: {title_type}
  (Options: with a number e.g. "5 steps to...", with a promise of an outcome e.g. "How to achieve X without Y", with a question e.g. "Does your X suffer from a lack of Y?", with provocation e.g. "Why most X will never achieve Y", or other)
- Keywords that should be included in the title: {keywords}
- Tone/Style: {tone}

==============================
EMBEDDED DATA (Knowledge Base)
==============================
{embedded_data}

==============================
OUTPUT INSTRUCTIONS
==============================

## PART 1: WEBINAR TITLES

Based on the information above, propose **10 webinar titles** that are distinct from each other. Use different approaches and ways of presenting the benefits of participating. Include keywords related to the topics covered in the webinar in the title.

For each title, provide:
- **Title** (attention-grabbing and relevant)
- **Type** (number, promise, question, provocation, etc.)
- **Why it works** (1 sentence explaining its appeal)

---

## PART 2: WEBINAR CONTENT IDEAS

Prepare **10 ideas for the content portion** of the webinar. Each element should allow for a 10-15-minute presentation. You will choose 3 of these for the final webinar.

For each content idea, provide:

### Content Idea [Number]
- **Title/Topic**: [Catchy name for this segment]
- **Category**: [Mindset/Opportunities/Systems & Solutions]
- **Duration**: 10-15 minutes
- **Key Points to Cover**:
  1. [Point 1]
  2. [Point 2]
  3. [Point 3]
- **Connection to Offer**: [How this segment naturally leads to or supports your course/program]
- **Emotional Hook**: [What emotion or realization you want to trigger]

---

## PART 3: RECOMMENDED WEBINAR STRUCTURE

Based on the content ideas above, suggest a recommended combination of 3 content segments that would create the most compelling webinar flow:

1. **Opening Segment** (Mindset/Belief shifting) - Which content idea and why
2. **Middle Segment** (Opportunity/Urgency) - Which content idea and why
3. **Closing Segment** (Solution/System reveal) - Which content idea and why

Explain why this combination creates the optimal flow for conversion.

---

## PART 4: BONUS ELEMENTS

Suggest additional webinar elements:
- **3 Interactive Elements** (polls, Q&A prompts, exercises)
- **2-3 Transition Phrases** (to smoothly move from content to offer)
- **1 Powerful Closing Statement** (to end before the pitch)

""" + IMPORTANT_INSTRUCTIONS
webinar_title_content_prompt_embedding = """
Help me create a catchy title for my sales webinar that will promote my course/program, and prepare content ideas for the webinar that will attract ideal prospects, overcome limiting beliefs, show opportunities, and present solutions.
"""