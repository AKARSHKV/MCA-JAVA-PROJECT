from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE

OUT = r'C:\college project\snapsell (1)\Snapsell_Project_Documentation.docx'

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
sec.left_margin, sec.right_margin = Inches(.69), Inches(.69)
sec.top_margin, sec.bottom_margin = Inches(.92), Inches(.85)
sec.header_distance, sec.footer_distance = Inches(.4), Inches(.4)

# Explicitly reproduce the reference report's text hierarchy.
def set_font(style, name='Cambria', size=12, bold=None, color='000000'):
    style.font.name = name
    style.font.size = Pt(size)
    if bold is not None: style.font.bold = bold
    style.font.color.rgb = RGBColor.from_string(color)
    style._element.rPr.rFonts.set(qn('w:eastAsia'), name)

normal = doc.styles['Normal']
set_font(normal, 'Cambria', 12)
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.space_before = Pt(0)
normal.paragraph_format.space_after = Pt(0)
body = doc.styles['Body Text']
set_font(body, 'Cambria', 12)
body.paragraph_format.line_spacing = 1.5
body.paragraph_format.space_after = Pt(0)
for name, size in [('Heading 1',16),('Heading 2',14),('Heading 3',12)]:
    st=doc.styles[name]; set_font(st,'Cambria',size,True)
    st.paragraph_format.keep_with_next=True
    st.paragraph_format.space_before=Pt(8 if name!='Heading 3' else 4)
    st.paragraph_format.space_after=Pt(2)
    if name=='Heading 1': st.paragraph_format.page_break_before=False

# Helpers

def shade(cell, fill='E7E6E6'):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),fill); tcPr.append(shd)

def repeat_table_header(row):
    trPr=row._tr.get_or_add_trPr(); h=OxmlElement('w:tblHeader'); h.set(qn('w:val'),'true'); trPr.append(h)

def add_page_field(paragraph):
    run=paragraph.add_run(); fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); run._r.addnext(fld)

# Footer page number, consistent with a formal project report.
footer=sec.footer.paragraphs[0]
footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=footer.add_run(); r.font.name='Cambria'; r.font.size=Pt(12)
add_page_field(footer)

# Cover page.
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(38)
r=p.add_run('[INSTITUTION NAME]'); r.bold=True; r.font.name='Cambria'; r.font.size=Pt(16)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(26)
r=p.add_run('Project Based Practical Report'); r.bold=True; r.font.name='Cambria'; r.font.size=Pt(14)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(20)
r=p.add_run('SNAPSELL'); r.bold=True; r.font.name='Cambria'; r.font.size=Pt(22)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('STUDENT MARKETPLACE WEB APPLICATION'); r.bold=True; r.font.name='Cambria'; r.font.size=Pt(16)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(25)
p.add_run('Submitted in partial fulfilment of the requirements for\n[COURSE / PROGRAMME]').font.name='Cambria'
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(22)
p.add_run('Submitted by').font.name='Cambria'
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('[STUDENT NAME]\n[REGISTER NUMBER]'); r.bold=True; r.font.name='Cambria'; r.font.size=Pt(14)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(16)
p.add_run('Under the Guidance of\n[GUIDE NAME]').font.name='Cambria'
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(28)
p.add_run('[DEPARTMENT / INSTITUTION]\nAcademic Year 2026–2027').font.name='Cambria'
doc.add_page_break()

# Contents page (section list without guessed page numbers).
doc.add_heading('TABLE OF CONTENTS', level=1)
contents=[
'1. INTRODUCTION','2. OBJECTIVES OF THE PROJECT','3. SCOPE OF THE PROJECT',
'4. SOFTWARE SPECIFICATIONS','5. REQUIREMENTS ANALYSIS','6. SYSTEM DESIGN',
'7. DATABASE DESIGN','8. MODULE DESCRIPTION','9. SYSTEM WORKFLOWS',
'10. SECURITY AND VALIDATION','11. INSTALLATION AND OPERATION',
'12. TESTING AND VERIFICATION PLAN','13. LIMITATIONS AND FUTURE ENHANCEMENTS','14. CONCLUSION','APPENDIX A. ABBREVIATIONS','APPENDIX B. PROJECT STRUCTURE']
for item in contents:
 p=doc.add_paragraph(item, style='Body Text'); p.paragraph_format.left_indent=Inches(.25); p.paragraph_format.line_spacing=1.25

def h1(text): doc.add_heading(text, level=1)
def h2(text): doc.add_heading(text, level=2)
def h3(text): doc.add_heading(text, level=3)
def para(text):
 p=doc.add_paragraph(text, style='Body Text'); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY; return p

def table(headers, rows, widths=None):
 t=doc.add_table(rows=1, cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
 repeat_table_header(t.rows[0])
 for i,x in enumerate(headers):
  c=t.rows[0].cells[i]; c.text=x; shade(c)
  for run in c.paragraphs[0].runs: run.bold=True; run.font.name='Cambria'; run.font.size=Pt(12)
 for row in rows:
  cells=t.add_row().cells
  for i,x in enumerate(row):
   cells[i].text=str(x); cells[i].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   for p in cells[i].paragraphs:
    p.paragraph_format.line_spacing=1.0; p.paragraph_format.space_after=Pt(2)
    for run in p.runs: run.font.name='Cambria'; run.font.size=Pt(12)
 if widths:
  for row in t.rows:
   for i,w in enumerate(widths): row.cells[i].width=Inches(w)
 doc.add_paragraph().paragraph_format.space_after=Pt(3)
 return t

h1('1. INTRODUCTION')
h2('Background and Project Overview')
para('SnapSell is a web application for a student community marketplace. It provides a shared place for students to publish items for sale, browse available listings, contact sellers, save items for later, and review completed seller interactions. The project is implemented as a Java web application using Spring Boot, Thymeleaf, Spring Security, Spring Data JPA, and MySQL.')
para('The application is intended to make peer-to-peer exchange easier within a college environment. A listing brings together a title, description, category, price, condition, seller, availability status, and one or more images. Account details include college-related information such as year, branch, and hostel, supporting a campus-focused setting.')
h2('Problem Statement')
para('Students often rely on informal messages and scattered online groups to find used books, electronics, furniture, and other goods. Such channels can make it difficult to compare items, identify a seller, retain a list of interesting products, or continue a conversation about a specific listing. SnapSell addresses these needs through listing pages tied to user accounts and direct buyer-seller conversations.')
h2('Purpose of This Report')
para('This report describes the application visible in the supplied source tree: its goals, requirements, architecture, data model, main workflows, setup assumptions, and areas for future improvement. It documents implementation evidence from the repository and does not claim that unobserved features or tests have been completed.')

h1('2. OBJECTIVES OF THE PROJECT')
h2('Primary Objective')
para('The primary objective is to develop a student marketplace that lets registered users publish and discover second-hand items through a browser based interface, with account controls and supporting communication features.')
h2('Functional Objectives')
for x in [
'Provide registration, login, logout, and role-aware access using Spring Security.',
'Allow users to create listings with descriptions, categories, prices, condition values, and uploaded images.',
'Allow visitors and signed-in users to browse listings and view listing details.',
'Allow sellers to view and manage their own listings, including marking an item sold or deleting it.',
'Allow users to start a conversation about a listing and exchange messages with the other participant.',
'Allow users to add or remove listings from a wishlist and submit seller reviews.',
'Provide an administrator area for user management and listing moderation.',
'Offer a category-based price suggestion using the minimum, maximum, and average prices from available and sold listings.'
]:
 p=doc.add_paragraph(x,style='List Paragraph'); p.paragraph_format.left_indent=Inches(.3); p.paragraph_format.first_line_indent=Inches(-.18); p.paragraph_format.line_spacing=1.5
h2('Quality Objectives')
para('The project organizes Java code into controllers, services, repositories, entities, configuration, and data transfer objects. It uses validation annotations, JPA mappings, password encoding, and server-side route protection to support maintainability and safer account handling.')

h1('3. SCOPE OF THE PROJECT')
h2('Included Functions')
para('The current implementation covers student accounts, listings, categories, listing images, conversations, messages, wishlists, reviews, and administrative management. Listing status values include AVAILABLE, SOLD, and HIDDEN; item condition values include NEW, LIKE_NEW, GOOD, and FAIR. Listing pages and authentication templates are part of the Thymeleaf user interface.')
h2('User Roles')
table(['Role','Main responsibilities'],[
('Student / registered user','Browse listings; create and manage personal listings; save listings; contact sellers; send messages; submit reviews where permitted.'),
('Administrator','Open the admin dashboard; manage users; toggle user blocking; review and delete listings.'),
('Visitor','Open public home and listing pages and access registration or login.')],[1.55,5.3])
h2('Boundaries and Assumptions')
para('The codebase is configured for a local MySQL database named snapsell and a local web server port of 8080. Listing image uploads are limited by the application configuration to 5 MB per file and 10 MB per request. Deployment beyond a local or classroom environment requires environment-specific database credentials, secure hosting, and a reviewed file-storage strategy.')
para('The repository does not establish a formal payment or escrow workflow. The application supports communication and item status management; users must arrange payment and handover outside any documented in-app payment system.')

h1('4. SOFTWARE SPECIFICATIONS')
h2('Technology Stack')
table(['Component','Technology / version evidence','Purpose'],[
('Language','Java 17','Application implementation and runtime.'),
('Application framework','Spring Boot 3.2.5','Web application configuration and runtime.'),
('Web and views','Spring MVC, Thymeleaf','Route handling and server-rendered pages.'),
('Persistence','Spring Data JPA / Hibernate','Entity mapping and repository access.'),
('Database','MySQL Connector/J 8.3.0','Relational storage through MySQL.'),
('Authentication','Spring Security 6; BCrypt password encoder','Login processing, route access rules, and password encoding.'),
('Build','Apache Maven Wrapper','Dependency management and build lifecycle.'),
('Packaging','WAR','Deployable archive; Tomcat dependency is marked provided.'),
('Client assets','HTML, CSS, JavaScript','Browser presentation and interactive behavior.')],[1.3,2.5,3.05])
h2('Minimum Development Environment')
table(['Resource','Recommended baseline'],[
('Processor','Modern dual-core 64-bit CPU'),('Memory','8 GB RAM recommended for IDE, database, and application together'),
('Storage','At least 2 GB free for tools, dependencies, and uploads'),
('Software','JDK 17, MySQL 8 compatible server, and a modern browser')],[1.6,5.25])
para('The CPU, memory, and storage values above are practical development recommendations, not enforced hardware limits in the source code.')

h1('5. REQUIREMENTS ANALYSIS')
h2('Functional Requirements')
table(['ID','Requirement'],[
('FR-01','The system shall allow a user to register an account and authenticate with the configured login page.'),
('FR-02','The system shall restrict administrative routes to users with the ADMIN role.'),
('FR-03','An authenticated user shall be able to create a listing with category, description, price, condition, and images.'),
('FR-04','Users shall be able to browse and view listing details.'),
('FR-05','A seller shall be able to view personal listings, change sale status, and remove a listing.'),
('FR-06','A user shall be able to save or remove a listing from the wishlist.'),
('FR-07','Users shall be able to start and continue conversations about listings.'),
('FR-08','The system shall support seller reviews and ratings through the review workflow.'),
('FR-09','An administrator shall be able to view users, block or unblock users, and moderate listings.'),
('FR-10','The price suggestion endpoint shall report price statistics for a selected category when data is available.')],[.72,6.13])
h2('Non-Functional Requirements')
for x in [
'Security: authenticate protected actions and apply role checks to administrative functions.',
'Usability: present listing details, account actions, and feedback through consistent web pages.',
'Maintainability: keep request handling, business services, persistence, and templates in separate project areas.',
'Data integrity: persist related marketplace records through entity relationships and database constraints.',
'Portability: use Maven and standard Java application packaging, with environment settings supplied for the target machine.'
]:
 p=doc.add_paragraph(x,style='List Paragraph'); p.paragraph_format.left_indent=Inches(.3); p.paragraph_format.first_line_indent=Inches(-.18)

h1('6. SYSTEM DESIGN')
h2('Application Architecture')
para('SnapSell follows a layered Spring MVC structure. A browser sends a request to a controller. The controller validates input and coordinates a service or repository operation. Repositories use Spring Data JPA to read or write entity records in MySQL. Thymeleaf templates render HTML responses, while static CSS and JavaScript provide presentation and client-side interactions.')
table(['Layer','Project packages / resources','Responsibility'],[
('Presentation','src/main/resources/templates; static/css and static/js','Thymeleaf pages and browser assets.'),
('Request handling','controller','Login, listing, chat, review, wishlist, pricing, and admin routes.'),
('Business services','service','User, listing, category, chat, review, and wishlist operations.'),
('Persistence','repository','Spring Data interfaces for entities and queries.'),
('Domain model','entity','JPA records for users, listings, categories, images, messages, conversations, reviews, and wishlists.'),
('Configuration','config; application.properties','Security, web configuration, server, database, and upload settings.')],[1.2,2.7,2.95])
h2('Request and Response Flow')
para('A typical listing workflow begins when the browser requests a page or submits a form. Spring Security evaluates the request. The controller then checks the submitted values and calls the relevant application service. The service and repository load or update JPA entities. The controller returns a Thymeleaf view or redirects to the updated page. Image files are handled through the upload utility and their references are associated with listing image records.')

h1('7. DATABASE DESIGN')
para('The persistence model is relational and centers on users, listings, and categories. Supporting records represent listing images, conversations, messages, reviews, and wishlists. Exact physical column names and constraints are generated or updated through the configured JPA schema behavior.')
table(['Entity','Important data','Relationship summary'],[
('User','Name, email, password hash, phone, college, year, branch, hostel, role, verification and blocked flags, rating average.','A user can publish listings and participate in conversations, messages, wishlists, and reviews.'),
('Category','Name and icon.','A category groups listings.'),
('Listing','Seller, category, title, description, price, condition, status, created and updated timestamps.','Each listing belongs to a seller and category and may contain listing images.'),
('ListingImage','Image URL and primary-image flag.','Each image belongs to a listing.'),
('Conversation','Listing, buyer, seller, creation time.','Connects two users around one listing and contains messages.'),
('Message','Conversation, sender, content, sent time, read flag.','Each message belongs to a conversation and has a sender.'),
('Wishlist','User, listing, added time.','Associates a user with a saved listing.'),
('Review','Reviewer, seller, listing, rating, comment, creation time.','Records a rating and comment associated with a seller and listing.')],[1.15,2.8,2.9])
h2('Data Lifecycle Notes')
para('Listing creation and update timestamps are set by entity lifecycle callbacks. Listing status is used to represent whether an item is available, sold, or hidden. Conversations and messages retain the listing context, while reviews connect the reviewer, seller, and listing for traceability.')

h1('8. MODULE DESCRIPTION')
h2('Authentication and User Management')
para('AuthController serves registration and login pages and handles registration submissions. Spring Security processes login requests, redirects administrators to the admin area, and redirects other authenticated users to the home page. The security configuration defines public routes and requires authentication for other protected routes. BCryptPasswordEncoder is configured for password encoding.')
h2('Listings and Images')
para('ListingController serves the listing catalogue, detail page, creation form, and personal listings page. Authenticated users can submit listings, mark them sold, or delete their own listings through the supported routes. Listing data includes price, condition, status, category, seller, timestamps, and associated images.')
h2('Messaging')
para('ChatController provides an inbox, conversation view, conversation start action tied to a listing, and message submission. Conversation records associate a buyer and seller with the listing context; message records retain sender, content, timestamp, and read state.')
h2('Wishlist and Reviews')
para('WishlistController supports viewing saved listings and adding or removing a listing. ReviewController provides a review form and a submission route. The review model stores a rating and comment tied to the reviewer, seller, and listing.')
h2('Administration')
para('AdminController presents an administrator dashboard and user and listing management pages. The available operations include changing a user’s blocked status and deleting a listing. The security configuration protects the /admin route family with the ADMIN role.')
h2('Price Suggestion')
para('The price suggestion route accepts a category identifier. It considers available listings for the category and sold listings in that category, then calculates minimum, maximum, average, and count values for listings with prices. The result is returned as JSON for the browser interface.')

h1('9. SYSTEM WORKFLOWS')
h2('Account Registration and Login')
para('A visitor opens the registration page and submits account details. The application validates the request and creates the account if accepted. The user then signs in through the configured login form. On success, an administrator is directed to the admin dashboard; another user is directed to the home page. Logout returns the browser to the login page.')
h2('Create and Manage a Listing')
para('An authenticated seller opens the listing form, enters item details, selects a category and condition, and uploads images. The application stores listing data and image references. The seller can later view personal listings, mark an item sold, or delete it. Visitors can browse the catalogue and open details for a listing.')
h2('Buyer and Seller Communication')
para('A buyer starts a conversation from a listing. The application resolves the listing and participants, creates or retrieves the conversation, and shows the conversation page. Each submitted message is stored under that conversation with its sender and timestamp.')
h2('Wishlist, Review, and Administration Actions')
para('A signed-in user can save a listing to the wishlist and remove it later. A review can be submitted through the review form. Administrators use dedicated management pages to inspect users and listings, toggle blocked status, and remove moderated listings.')

h1('10. SECURITY AND VALIDATION')
para('Spring Security uses a custom login page, a custom success handler, a logout route, and explicit public and protected URL patterns. The admin route family is limited to the ADMIN role. A BCrypt password encoder is present in the security configuration. Registration and listing requests use DTOs and validation annotations where defined.')
para('Before deployment, confirm that every state-changing controller action checks the authenticated user’s role and ownership of the target record. Use HTTPS and secure cookie settings in production. Keep database credentials outside source control, review uploaded file type and storage controls, and ensure user-provided text is safely rendered in templates. These items are deployment and review considerations, not claims that a security audit has been completed.')

h1('11. INSTALLATION AND OPERATION')
h2('Prerequisites')
para('Install a Java 17 JDK and a compatible MySQL server. Ensure Maven Wrapper scripts are available in the project root. The configured application port is 8080. Configure database connection values for the local environment before starting the application.')
h2('Database Configuration')
para('The application.properties file points to a local MySQL database named snapsell and enables database creation if it does not already exist. Hibernate schema behavior is set to update. Use a dedicated local development account and verify the configured username and password on the target system. Do not publish credentials in a report or repository.')
h2('Run the Application')
for x in ['Open a terminal in the snapsell project directory.','Start MySQL and confirm the database account can connect.','Run the Maven Wrapper command: mvnw.cmd spring-boot:run','Open http://localhost:8080 in a web browser.']:
 p=doc.add_paragraph(x,style='List Number'); p.paragraph_format.line_spacing=1.25
para('The Maven project is packaged as a WAR and marks the Tomcat starter as provided, which supports external Tomcat deployment. Confirm the target Tomcat version and deployment configuration before deploying the WAR outside the development environment.')

h1('12. TESTING AND VERIFICATION PLAN')
para('No test source files were present in the inspected src/test tree. The following cases form a verification plan and should be executed in the intended environment before release; they are not reported here as completed test results.')
table(['Area','Verification case','Expected result'],[
('Authentication','Register valid and invalid account data; sign in and sign out.','Valid accounts can authenticate; invalid submissions show a clear failure; logout ends the authenticated session.'),
('Access control','Open protected pages while signed out and attempt admin routes as a student.','Protected routes require login; admin routes require the ADMIN role.'),
('Listings','Create a listing with valid data and images; inspect details; mark sold; delete personal listing.','Listing data and image references persist and status or deletion is reflected in the UI.'),
('Wishlist','Add the same listing, remove it, and reload the wishlist.','Saved listing state persists and removal is reflected.'),
('Messaging','Start a conversation and send messages between participants.','Messages appear in the correct conversation with sender and time information.'),
('Reviews','Submit allowed and invalid ratings or comments.','Valid reviews are stored; invalid values are rejected by validation.'),
('Administration','Toggle a user block state and remove a listing.','Authorized actions update the relevant records; unauthorized users cannot perform them.'),
('Price suggestion','Request statistics for a category with and without comparable records.','The endpoint returns min, max, average, count, or an unavailable response when no price data exists.')],[1.05,2.85,2.95])

h1('13. LIMITATIONS AND FUTURE ENHANCEMENTS')
para('The current repository provides the main marketplace workflows but does not document a production hosting setup, payment processing, delivery tracking, or a formal test suite. The application stores uploaded images under a local project uploads area in the inspected workspace; production storage and backup behavior should be defined before deployment.')
for x in [
'Add automated unit, controller, repository, and integration tests for account access, listing ownership, conversation participants, and admin operations.',
'Add pagination and filtering for large listing catalogues and conversation histories.',
'Improve deployment configuration with environment variables, HTTPS, secure session settings, database migrations, backups, and managed media storage.',
'Add moderation reporting, notification preferences, and clear listing lifecycle rules.',
'Improve accessibility and responsive behavior through keyboard, screen-reader, and mobile layout reviews.',
'Add a controlled payment or handover workflow only if the project requirements call for it.'
]:
 p=doc.add_paragraph(x,style='List Paragraph'); p.paragraph_format.left_indent=Inches(.3); p.paragraph_format.first_line_indent=Inches(-.18)

h1('14. CONCLUSION')
para('SnapSell is a Spring Boot based student marketplace that brings item listings, seller contact, wishlists, reviews, and administrative controls together in one web application. Its layered structure separates browser pages, request controllers, services, repositories, and JPA entities, while MySQL provides persistent storage.')
para('The project demonstrates how a college-focused marketplace can support discovery and communication around used goods. Its current implementation supplies a useful foundation for further work on automated verification, access checks, deployment hardening, and operational reliability. The report is based on the source available in the project workspace; student and institution details on the cover are intentionally left for completion.')

h1('APPENDIX A. ABBREVIATIONS')
table(['Abbreviation','Meaning'],[
('API','Application Programming Interface'),('CSS','Cascading Style Sheets'),
('DTO','Data Transfer Object'),('HTML','HyperText Markup Language'),
('HTTP','HyperText Transfer Protocol'),('IDE','Integrated Development Environment'),
('JPA','Java Persistence API'),('MVC','Model-View-Controller'),
('ORM','Object-Relational Mapping'),('SQL','Structured Query Language'),
('UI','User Interface'),('URL','Uniform Resource Locator')],[1.25,5.6])

h1('APPENDIX B. PROJECT STRUCTURE')
para('The main application source is organized under the com.snapsell.snapsell package. The following directories represent the primary functional areas in the repository:')
table(['Path','Contents'],[
('src/main/java/.../config','Spring Security and web configuration.'),
('src/main/java/.../controller','HTTP controllers for authentication, administration, listings, chat, reviews, wishlists, and price suggestions.'),
('src/main/java/.../dto','Request data objects used at web boundaries.'),
('src/main/java/.../entity','JPA entities and domain enumerations.'),
('src/main/java/.../repository','Spring Data repository interfaces.'),
('src/main/java/.../service','Application services for users, categories, listings, chat, reviews, and wishlists.'),
('src/main/java/.../util','File upload helper.'),
('src/main/resources/templates','Thymeleaf page templates.'),
('src/main/resources/static','CSS and JavaScript assets.'),
('src/main/resources/application.properties','Application, database, upload, and server configuration.'),
('uploads','Local listing image files used by the application.')],[2.65,4.2])
# Keep paragraphs together where reasonable and avoid orphan headings.
for p in doc.paragraphs:
 if p.style.name.startswith('Heading'):
  p.paragraph_format.keep_with_next=True

props=doc.core_properties
props.title='SnapSell Student Marketplace Project Documentation'
props.subject='Academic project report'
props.author=''
props.keywords='SnapSell, student marketplace, Spring Boot, project documentation'
doc.save(OUT)
print(OUT)



