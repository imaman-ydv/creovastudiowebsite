from django.core.management.base import BaseCommand
from agency.models import Faq, NavigationItem, ProcessStep, PublicPage, Service, Project, SiteSettings

class Command(BaseCommand):
    help = 'Add the first editable Creova Studio content set without overwriting admin edits.'
    def handle(self, *args, **options):
        SiteSettings.objects.get_or_create(pk=1)
        for position, (label, url) in enumerate([('Home', '/'), ('Services', '/services'), ('Our Work', '/work'), ('How We Work', '/how-we-work'), ('About', '/about'), ('Insights', '/insights')], 1):
            NavigationItem.objects.get_or_create(url=url, defaults={'label': label, 'position': position})
        steps = [
            ('Discover', 'We learn about your business, audience and goals.'),
            ('Define', 'Together, we agree on the project scope and direction.'),
            ('Design', 'We explore ideas, share progress and refine the details.'),
            ('Deliver', 'We build, prepare and launch your finished work.'),
        ]
        for order, (title, description) in enumerate(steps, 1):
            ProcessStep.objects.get_or_create(sort_order=order, defaults={'title': title, 'description': description})
        faqs = [
            ('What does Creova Studio do?', 'We work across branding, web and app development, UI/UX design, graphic design, 3D motion graphics, films and ads, and digital marketing.'),
            ('Can you build apps as well as websites?', 'Yes. Creova Studio builds websites and apps for iPhone, Android, Windows and macOS.'),
            ('How does a project get started?', 'Share your goals and what you want to make through the contact form. We will discuss the scope and a suitable next step.'),
            ('Can I work with Creova on one service only?', 'Yes. Start with the service that matches your need; the project scope can be discussed with the team.'),
        ]
        for order, (question, answer) in enumerate(faqs, 1):
            Faq.objects.get_or_create(sort_order=order, defaults={'question': question, 'answer': answer})
        pages = [
            ('home', 'Make your next move unforgettable', 'Independent creative studio for brands ready to grow.', 'We build distinctive brands and digital experiences—from the first idea to the final frame.'),
            ('about', 'Crafting the unforgettable', 'Your story, our creativity — together.', 'Creova Studio is a creative digital agency bringing strategy, design and technology together.'),
            ('how-we-work', 'Good work is built together', 'A clear process, from first conversation to launch.', 'Discover. Define the opportunity and audience.\nDesign. Explore and refine the right direction.\nBuild. Make the experience real and ready to launch.'),
            ('contact', 'Let’s make something great.', 'Tell us what you are building.', 'Share a little about your project and our team will get back to you.'),
            ('industries', 'Ideas made for real industries', 'Flexible creative and technology services for ambitious teams.', 'We partner with teams across retail, property, hospitality, education and emerging brands.'),
            ('careers', 'Make good things with good people', 'Creova Studio opportunities.', 'No current openings are listed. Send your portfolio to studiocreova@gmail.com.'),
            ('insights', 'Notes from the studio', 'Ideas on design, technology and growing brands.', 'New articles will appear here when the team publishes them.'),
            ('pricing', 'A scope that fits your goals', 'Every project starts with a conversation.', 'Tell us what you need and we will prepare a tailored scope and estimate.'),
        ]
        for slug, title, description, body in pages:
            PublicPage.objects.get_or_create(slug=slug, defaults={'title': title, 'description': description, 'body': body})
        services = [
            ('Branding', 'brand-identity', 'Strategy and identity systems that make a brand feel unmistakably yours.', 'Naming, positioning, visual identity and brand guidelines.'),
            ('Web Development', 'web-development', 'Thoughtful, high-performing websites made to move your business forward.', 'Responsive websites, custom web applications and ongoing improvements.'),
            ('UI/UX Design', 'ui-ux-design', 'Clear digital experiences that feel natural from the first interaction.', 'Research, user flows, interface design, prototypes and design systems.'),
            ('Graphic Design', 'graphic-design', 'Visual communication for every place your brand shows up.', 'Campaigns, social creative, print and marketing collateral.'),
            ('3D Motion Graphics', '3d-motion-graphics', 'Bring ideas and products to life with movement and dimension.', '3D visuals, product animation and motion design.'),
            ('Films & Ads', 'films-and-ads', 'Cinematic stories and campaign creative with a clear point of view.', 'Concepts, production, editing and short-form advertising.'),
            ('Digital Marketing', 'digital-marketing', 'A considered digital presence built to reach the right audience.', 'Campaign planning, content and search-focused growth.'),
        ]
        for order, (title, slug, summary, body) in enumerate(services, 1):
            Service.objects.get_or_create(slug=slug, defaults={'title': title, 'summary': summary, 'body': body, 'sort_order': order})
        Project.objects.get_or_create(slug='royal-stick-enterprises', defaults={'title': 'Royal Stick Enterprises', 'category': 'Branding · Website · Catalogue', 'summary': 'A brand identity, materials catalogue and responsive website for a packaging supplier.', 'body': 'Royal Stick Enterprises serves packaging, self-adhesive label and converting businesses with filmic facestock, paper facestock and release liners. Creova Studio designed the Royal Stick logo and premium materials catalogue, then built a responsive website to introduce the company, organise its product ranges, explain industry applications, and make enquiries easy.', 'external_url': 'https://imaman-ydv.github.io/royalstick/', 'featured': True, 'is_published': True})
        self.stdout.write(self.style.SUCCESS('Creova Studio starter content is ready.'))
