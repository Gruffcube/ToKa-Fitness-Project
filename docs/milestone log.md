# Milestone Log

## Planning and documentation

### Database documentation

2026-11-25 - Start database documentation
2026-11-25 - Finish database documentation

### API documentation

2026-11-25 - Start API documentation

### Writing code

2026-11-25 - Start writing Flask bootstrap
2026-11-25 - Start turning db docs into SQLAlchemy models
2026-11-27 - Create and test database filesystem
2026-11~ - Add many services such as courses
2026-12~ - Add user interface, reuse CSS from design docs. 
2026-12-07 - Add chat channels

## What I would do differently

If I was going to start this project again, I would most likely stay away from Flask-Security-Too and use Flask Login instead. This is because Flask-Security-Too is not only restrictive, but offers features like email verification that I cannot use anyway (due to constraints like lack of a domain name etc.). 

I also would split up the blueprints into multiple smaller ones (auth, courses, channels, etc.) instead of just `main_bp` and `api_bp`. This increases maintainability. 

The overall code structure of this site is very messy and unorganized. This is partially due to time constraints, and lack of experience. 

Services commit in this project. This is not an industry standard, and often leads to bugs and strange behavior later on. Instead, I would run flush() when needed, and only commit in routes. This also slows down batch operations significantly. 