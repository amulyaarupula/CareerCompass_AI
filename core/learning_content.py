"""Career-aware lesson content for CareerCompass AI roadmaps.

The roadmap topics remain the source of truth in services.COMPLETE_ROADMAPS.
This module turns each selected topic into a structured lesson using a
subject-specific lesson family and career context.
"""

from urllib.parse import quote


CAREER_FAMILY = {
    "AI / Machine Learning Developer": "machine_learning",
    "Software Developer": "programming",
    "Web Developer": "web",
    "Data Analyst": "data",
    "Cybersecurity Analyst": "security",
    "Frontend Developer": "frontend",
    "Backend Developer": "backend",
    "Full Stack Developer": "web",
    "Mobile App Developer": "mobile",
    "Cloud Developer": "cloud",
    "Game Developer": "game",
    "Generative AI Developer": "generative_ai",
    "DevOps Engineer": "devops",
    "Computer Vision Engineer": "computer_vision",
    "NLP Engineer": "nlp",
    "Data Scientist": "data_science",
    "Data Engineer": "data_engineering",
    "AI Research Scientist": "research",
    "Robotics Engineer": "robotics",
    "Cybersecurity Engineer": "security",
    "UI/UX Designer": "design",
    "Database Administrator": "database",
    "QA Automation Engineer": "testing",
    "MLOps Engineer": "mlops",
    "Business Intelligence Developer": "business_intelligence",
}

# Topic-specific lesson tracks. Each track supplies its own explanation,
# concepts, practice, example and resources instead of repeating one paragraph.
LESSON_TRACKS = {
    "programming": {
        "focus": "writing reliable programs and breaking problems into small steps",
        "concepts": ["syntax and expressions", "control flow", "functions and reusable logic", "debugging and readable code"],
        "explanation": "Start by understanding the language constructs used by this topic. Trace a small program by hand, identify its inputs and outputs, then separate repeated logic into functions. As the topic becomes more advanced, consider edge cases, time and space cost, and maintainability.",
        "example": "A simple marks program can read a list of marks, calculate the average, and print a grade. The same approach applies to larger programs: validate input, process data, and return a clear result.",
        "code": 'marks = [78, 85, 91]\naverage = sum(marks) / len(marks)\nprint(f"Average: {average:.1f}")',
        "exercise": "Write a small program that accepts five values, validates them, and reports the minimum, maximum and average. Then move the calculation into a reusable function and test an empty input case.",
        "project": "Build a command-line student record manager with add, search, update and summary operations. Store records in a file and handle invalid input gracefully.",
        "resources": [("Python Tutorial", "https://docs.python.org/3/tutorial/"), ("Git Handbook", "https://guides.github.com/introduction/git-handbook/")],
    },
    "machine_learning": {
        "focus": "turning prepared data into a measurable predictive model",
        "concepts": ["features and target variables", "training versus test data", "baseline models", "generalization and leakage"],
        "explanation": "In an AI/ML workflow, this topic belongs between data preparation and model evaluation. Identify what information is available at prediction time, create a simple baseline, train using only the training split, and compare predictions against unseen examples. Keep preprocessing inside the training workflow to avoid data leakage.",
        "example": "For house-price prediction, area, location and number of rooms can be input features, while sale price is the target. A regression model learns a relationship from past examples and estimates prices for new houses.",
        "code": 'from sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestRegressor\n\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.2, random_state=42\n)\nmodel = RandomForestRegressor(random_state=42)\nmodel.fit(X_train, y_train)\npredictions = model.predict(X_test)',
        "exercise": "Choose a small public dataset, identify its target and features, create a baseline, split the data, and record one suitable metric. Explain what the metric means in the problem context.",
        "project": "Create an end-to-end prediction notebook with data checks, a baseline, one improved model, evaluation results and a short limitations section.",
        "resources": [("Scikit-learn User Guide", "https://scikit-learn.org/stable/user_guide.html"), ("Google Machine Learning Crash Course", "https://developers.google.com/machine-learning/crash-course")],
    },
    "generative_ai": {
        "focus": "building language-model applications with controlled inputs and verifiable outputs",
        "concepts": ["tokens and context windows", "system and user instructions", "structured outputs", "grounding and evaluation"],
        "explanation": "Generative AI applications combine a model with prompts, application logic and data. Define the task and output schema, provide only the context needed, validate the model response, and handle refusals or malformed output. For factual tasks, ground responses in trusted documents and show the source used.",
        "example": "A college FAQ assistant can retrieve an approved answer from a handbook and ask a language model to explain it in simpler words. The application should not invent dates or policies that are absent from the handbook.",
        "code": 'prompt = (\n    "Summarize the following course note in 3 bullets.\\n"\n    "Return only information supported by the note.\\n\\n"\n    f"NOTE: {course_note}"\n)',
        "exercise": "Write three prompts for the same task: concise, step-by-step and JSON output. Test them with the same input and note where the response becomes inaccurate or inconsistent.",
        "project": "Build a small document question-answering assistant that chunks course notes, retrieves relevant passages, cites those passages and says when the answer is not present.",
        "resources": [("Hugging Face Learn", "https://huggingface.co/learn"), ("Google Gen AI Documentation", "https://ai.google.dev/gemini-api/docs")],
    },
    "data": {
        "focus": "converting raw records into defensible business or analytical findings",
        "concepts": ["data types and data quality", "filtering and aggregation", "descriptive statistics", "visual communication"],
        "explanation": "Begin with the question the analysis must answer. Inspect column types, missing values, duplicates and unusual records before calculating results. Use grouping and aggregation to compare segments, then select a chart that makes the comparison easy to interpret. Separate observations from assumptions.",
        "example": "A sales analyst can group transactions by month and product category, calculate revenue and order count, and compare seasonal changes. A chart should label units and show the period being compared.",
        "code": 'import pandas as pd\n\ndf = pd.read_csv("sales.csv")\ndf["revenue"] = df["quantity"] * df["unit_price"]\nmonthly = (df.groupby("month", as_index=False)\n             .agg(revenue=("revenue", "sum")))\nprint(monthly)',
        "exercise": "Download a public CSV, write five questions about it, clean the fields needed, and answer each question with a table or chart. Record any assumptions you make.",
        "project": "Prepare a sales or student-performance analysis with a cleaned dataset, summary metrics, three visualizations and a one-page insight report.",
        "resources": [("Pandas Getting Started", "https://pandas.pydata.org/docs/getting_started/"), ("Microsoft Learn: Power BI", "https://learn.microsoft.com/power-bi/")],
    },
    "data_science": {
        "focus": "combining statistical reasoning, feature engineering and predictive analysis",
        "concepts": ["problem formulation", "exploratory analysis", "feature construction", "validation and uncertainty"],
        "explanation": "A data-science task starts with a measurable question, not with an algorithm. Inspect the population represented by the data, explore distributions and relationships, construct useful features, and compare models against a simple baseline. Document uncertainty, limitations and possible sources of bias.",
        "example": "To estimate student outcomes, use attendance and earlier assessment results as candidate predictors. Keep the final examination result as the target and avoid including fields that reveal the answer indirectly.",
        "code": 'import pandas as pd\nfrom sklearn.model_selection import train_test_split\n\ndf = pd.read_csv("students.csv")\nX = df[["attendance", "internal_score"]]\ny = df["final_result"]\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.2, random_state=7\n)',
        "exercise": "Write a problem statement, identify the unit of observation, classify each column, and list two possible leakage or bias risks before modelling.",
        "project": "Complete a reproducible data-science case study from raw data to an evaluated model and a short non-technical recommendation.",
        "resources": [("Kaggle Learn", "https://www.kaggle.com/learn"), ("Scikit-learn User Guide", "https://scikit-learn.org/stable/user_guide.html")],
    },
    "data_engineering": {
        "focus": "moving dependable data from source systems into usable analytical storage",
        "concepts": ["source and destination schemas", "batch versus streaming", "idempotency", "data quality and orchestration"],
        "explanation": "A data pipeline extracts records from a source, validates and transforms them, then loads them into a destination. Design each step so a retry does not duplicate data. Track row counts, schema changes, failures and freshness, and make pipeline runs observable.",
        "example": "A daily pipeline can read order records, standardize timestamps, reject rows without an order identifier, calculate totals and load the validated records into a warehouse table.",
        "code": 'def transform_order(row):\n    if not row.get("order_id"):\n        raise ValueError("order_id is required")\n    row["amount"] = row["quantity"] * row["unit_price"]\n    return row',
        "exercise": "Design a pipeline for a daily CSV feed. Define input schema, validation rules, destination table, retry behaviour and three monitoring checks.",
        "project": "Build a scheduled ETL pipeline that loads a public dataset, validates records, writes a clean table and produces a run summary.",
        "resources": [("Apache Airflow Documentation", "https://airflow.apache.org/docs/"), ("Apache Spark Documentation", "https://spark.apache.org/docs/latest/")],
    },
    "database": {
        "focus": "storing, querying and protecting structured application data",
        "concepts": ["tables and relationships", "primary and foreign keys", "normalization", "indexes and transactions"],
        "explanation": "Model the entities and relationships before writing queries. Use primary keys to identify rows and foreign keys to enforce relationships. Normalize repeated facts where appropriate, add indexes for measured query needs, and use transactions when several updates must succeed together.",
        "example": "A booking system can store customers and appointments separately. Each appointment contains a customer_id foreign key, so one customer can have many appointments without repeating customer details in every row.",
        "code": 'CREATE TABLE appointments (\n    id INTEGER PRIMARY KEY,\n    customer_id INTEGER NOT NULL,\n    appointment_date DATE NOT NULL,\n    FOREIGN KEY (customer_id) REFERENCES customers(id)\n);',
        "exercise": "Design three related tables for a library or booking system. Mark primary keys, foreign keys and fields that should be unique, then write a join query.",
        "project": "Create a small relational database with schema, sample records, five useful queries and a backup-and-restore test.",
        "resources": [("PostgreSQL Documentation", "https://www.postgresql.org/docs/current/"), ("SQLBolt Interactive Lessons", "https://sqlbolt.com/")],
    },
    "web": {
        "focus": "connecting browser interfaces, server logic and persistent data",
        "concepts": ["HTTP request and response", "routing and templates", "forms and validation", "authentication and deployment"],
        "explanation": "A web application receives an HTTP request, maps it to a route, validates input, performs application logic and returns a response. Keep presentation separate from business rules, validate data on the server, and protect state-changing actions with authentication and CSRF protection.",
        "example": "In a course portal, the browser submits an enrolment form. The server validates the course identifier and seat availability, stores the enrolment, then redirects to a confirmation page.",
        "code": 'from django.http import HttpResponse\nfrom django.urls import path\n\ndef health(request):\n    return HttpResponse("Application is running")\n\nurlpatterns = [path("health/", health)]',
        "exercise": "Draw the request flow for a form submission. Identify the route, validation, database operation, success response and error response.",
        "project": "Build a small CRUD web application with form validation, login, database persistence and a deployed demo.",
        "resources": [("MDN Web Docs", "https://developer.mozilla.org/en-US/docs/Learn"), ("Django Documentation", "https://docs.djangoproject.com/en/stable/")],
    },
    "frontend": {
        "focus": "creating accessible, responsive interfaces with predictable state",
        "concepts": ["semantic HTML", "CSS layout and responsive breakpoints", "component composition", "state and event handling"],
        "explanation": "Build the interface from semantic elements and reusable components. Use CSS layout systems for different screen sizes, keep state close to the component that owns it, and make keyboard interaction and visible focus states part of the design rather than an afterthought.",
        "example": "A filter panel can keep the selected category in component state and render only matching cards. The selected state should also be visible to keyboard and screen-reader users.",
        "code": 'function FilterButton({ active, onClick, children }) {\n  return (\n    <button aria-pressed={active} onClick={onClick}>\n      {children}\n    </button>\n  );\n}',
        "exercise": "Create a responsive card grid with a navigation bar. Test at mobile and desktop widths and navigate the page using only a keyboard.",
        "project": "Build an accessible portfolio interface with search, category filters, responsive cards and a contact form.",
        "resources": [("MDN HTML and CSS", "https://developer.mozilla.org/en-US/docs/Learn"), ("React Learn", "https://react.dev/learn")],
    },
    "backend": {
        "focus": "designing dependable server-side services and APIs",
        "concepts": ["request validation", "business logic and data access", "REST resource design", "authentication and error handling"],
        "explanation": "Backend code should validate every incoming value, apply business rules in a clear service layer, and return consistent status codes and response structures. Keep secrets out of source control, restrict access to protected resources, and test both successful and invalid requests.",
        "example": "An appointment API should reject a request with a past date, verify that the doctor is available, save the appointment and return a resource identifier with an appropriate response code.",
        "code": 'from django.http import JsonResponse\n\ndef status_view(request):\n    return JsonResponse({"status": "ok"})',
        "exercise": "Specify a REST endpoint for creating a record. List required fields, validation rules, success status, and error responses for missing or invalid data.",
        "project": "Build a REST API for tasks or appointments with authentication, filtering, pagination and automated endpoint tests.",
        "resources": [("Django Documentation", "https://docs.djangoproject.com/en/stable/"), ("Django REST Framework", "https://www.django-rest-framework.org/tutorial/quickstart/")],
    },
    "security": {
        "focus": "identifying threats and reducing the attack surface of systems",
        "concepts": ["confidentiality, integrity and availability", "assets and threat modelling", "least privilege", "logging and incident response"],
        "explanation": "Start by identifying the asset, the threat actor and the possible impact. Apply layered controls: secure configuration, least-privilege access, patching, network boundaries and monitoring. In labs, work only on systems you own or have explicit permission to test, and record findings responsibly.",
        "example": "For a student portal, protect accounts with strong authentication, restrict database permissions, validate user input, keep audit logs and prepare a process to revoke compromised sessions.",
        "code": 'import hashlib\n\n# Demonstration of a file-integrity check\nwith open("report.pdf", "rb") as file:\n    digest = hashlib.sha256(file.read()).hexdigest()\nprint(digest)',
        "exercise": "Create a simple threat model for a login page: list assets, entry points, three likely threats, impact and a practical mitigation for each.",
        "project": "Harden a local test web application, document configuration changes, run an authorized security checklist and write a concise findings report.",
        "resources": [("OWASP Cheat Sheet Series", "https://cheatsheetseries.owasp.org/"), ("NIST Cybersecurity Framework", "https://www.nist.gov/cyberframework")],
    },
    "cloud": {
        "focus": "deploying applications on managed infrastructure with secure operations",
        "concepts": ["compute, storage and networking", "identity and access management", "regions and availability", "monitoring and cost control"],
        "explanation": "Map the application requirements to compute, storage, network and identity services. Grant only the permissions required, keep credentials in a secret manager, monitor health and resource use, and design backups and recovery before production deployment.",
        "example": "A web app can run on a managed compute service, store uploaded files in object storage, use a managed database and expose traffic through HTTPS with restricted network rules.",
        "code": 'from pathlib import Path\nimport os\n\n# Read configuration from the environment, not source code.\nDATABASE_URL = os.environ.get("DATABASE_URL")\nif not DATABASE_URL:\n    raise RuntimeError("DATABASE_URL is not configured")',
        "exercise": "Draw a deployment diagram for a small web app. Label compute, database, file storage, network boundary, secrets and monitoring.",
        "project": "Deploy a sample application to a cloud free tier or local cloud emulator. Add HTTPS, environment-based configuration, logs and a documented rollback plan.",
        "resources": [("AWS Skill Builder", "https://skillbuilder.aws/"), ("Microsoft Learn Azure", "https://learn.microsoft.com/azure/")],
    },
    "devops": {
        "focus": "automating repeatable builds, tests and deployments",
        "concepts": ["version control workflow", "build and test stages", "artifact management", "deployment and rollback"],
        "explanation": "A CI/CD pipeline should run the same checks on every change. Start with linting and automated tests, build a versioned artifact, then deploy to a test environment before production. Store credentials as protected secrets and make failed deployments easy to roll back.",
        "example": "When a developer pushes a commit, GitHub Actions can install dependencies, run unit tests and build a container image. A successful build can then be published for a controlled deployment.",
        "code": 'name: test\non: [push, pull_request]\njobs:\n  checks:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - uses: actions/setup-python@v5\n        with:\n          python-version: "3.12"\n      - run: pip install -r requirements.txt\n      - run: python manage.py check',
        "exercise": "Create a pipeline that installs project dependencies and runs the project's test or validation command. Make a deliberate failing test and observe the pipeline result.",
        "project": "Containerize a small application and automate its test, build and staging deployment with a documented rollback step.",
        "resources": [("GitHub Actions Documentation", "https://docs.github.com/actions"), ("Docker Get Started", "https://docs.docker.com/get-started/")],
    },
    "design": {
        "focus": "understanding user needs and turning them into clear interaction flows",
        "concepts": ["user goals and research", "information hierarchy", "wireframes and prototypes", "usability and accessibility"],
        "explanation": "Begin with the user's goal and the context in which the product is used. Organize information by importance, sketch low-fidelity flows before polishing visuals, and test a prototype with representative tasks. Record where users hesitate and revise the design based on evidence.",
        "example": "For an appointment-booking flow, users should first choose a service, then a date and available slot, review details and receive confirmation. Avoid asking for information before it is needed.",
        "code": "Design artefact: create a 3-screen flow — Search → Details → Confirmation. Annotate the primary action, validation message, loading state and empty state on each screen.",
        "exercise": "Choose one everyday task, interview two potential users, write their goal and pain points, then sketch a low-fidelity flow that removes one unnecessary step.",
        "project": "Create a Figma case study with research notes, user flow, wireframes, interactive prototype, usability findings and final design decisions.",
        "resources": [("Figma Learn", "https://help.figma.com/hc/en-us/categories/360002051613-Learn-design"), ("Material Design Guidelines", "https://m3.material.io/")],
    },
    "mobile": {
        "focus": "building mobile experiences that handle navigation, device state and connectivity",
        "concepts": ["widgets and layout constraints", "navigation and state", "local persistence", "permissions and lifecycle"],
        "explanation": "Mobile applications must adapt to small screens, changing orientation, intermittent connectivity and application lifecycle events. Separate UI from data logic, request permissions only when needed, and test on more than one screen size and Android version.",
        "example": "A notes app can show a list, open an editor, save changes locally and display a clear offline state. The user should not lose a draft when the app moves to the background.",
        "code": 'class Note {\n  final String title;\n  final String body;\n  Note(this.title, this.body);\n}',
        "exercise": "Create a two-screen mobile prototype and test back navigation, empty input, long text, rotation and a temporarily unavailable network.",
        "project": "Build a notes or expense-tracker app with local storage, input validation, navigation and a basic automated test suite.",
        "resources": [("Flutter Documentation", "https://docs.flutter.dev/"), ("Android Developers", "https://developer.android.com/guide")],
    },
    "game": {
        "focus": "combining game loops, player input, physics and feedback into playable mechanics",
        "concepts": ["game loop and frame update", "input and state", "collision and physics", "scenes and asset management"],
        "explanation": "A game repeatedly reads input, updates world state and renders a frame. Keep gameplay rules separate from visual effects, use the engine's physics system consistently, and profile frame time before optimizing. A playable prototype should prove one core mechanic before adding content.",
        "example": "In a platform game, player input changes horizontal velocity, gravity updates vertical velocity, and collision checks prevent the character from passing through platforms.",
        "code": 'void Update()\n{\n    float move = Input.GetAxis("Horizontal");\n    transform.Translate(Vector3.right * move * speed * Time.deltaTime);\n}',
        "exercise": "Create a scene with a controllable player, one obstacle and a restart condition. Test edge cases such as leaving the play area and repeated input.",
        "project": "Build a small 2D game with a start screen, one level, scoring, collision handling, sound and a short play-test report.",
        "resources": [("Unity Learn", "https://learn.unity.com/"), ("Unreal Engine Learning", "https://dev.epicgames.com/community/learning")],
    },
    "computer_vision": {
        "focus": "extracting useful information from images and video frames",
        "concepts": ["pixels and color spaces", "filtering and transformations", "features and labels", "detection metrics"],
        "explanation": "Images are arrays of pixel values. A computer-vision pipeline may resize and normalize an image, enhance useful structures, extract features or pass it through a trained model. Keep image dimensions and color-channel conventions consistent between training and inference.",
        "example": "A document scanner can detect page edges, correct perspective, convert the image to grayscale and apply thresholding to make text easier to read.",
        "code": 'import cv2\n\nimage = cv2.imread("page.jpg")\ngray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)\nblur = cv2.GaussianBlur(gray, (5, 5), 0)\nedges = cv2.Canny(blur, 50, 150)',
        "exercise": "Use three images with different lighting. Compare grayscale, blur and edge-detection results and explain which details are preserved or lost.",
        "project": "Create an image-processing tool that detects a chosen visual feature, displays the result and documents failure cases.",
        "resources": [("OpenCV Tutorials", "https://docs.opencv.org/4.x/d9/df8/tutorial_root.html"), ("PyTorch Tutorials", "https://pytorch.org/tutorials/")],
    },
    "nlp": {
        "focus": "representing text so software can classify, search or generate language",
        "concepts": ["normalization and tokenization", "sparse and dense representations", "sequence context", "language-model evaluation"],
        "explanation": "Text processing begins by defining the unit of analysis and cleaning only what is appropriate for the task. Tokenization converts text into model inputs; vector representations capture lexical or semantic information. Evaluate on held-out text and inspect errors across different writing styles.",
        "example": "A support-ticket classifier can tokenize ticket text, represent it using TF-IDF or embeddings, and predict a category such as billing, login or technical issue.",
        "code": 'from sklearn.feature_extraction.text import TfidfVectorizer\n\ntexts = ["reset my password", "invoice payment failed"]\nvectorizer = TfidfVectorizer()\nfeatures = vectorizer.fit_transform(texts)\nprint(features.shape)',
        "exercise": "Prepare ten short sentences for two categories. Compare simple keyword rules with TF-IDF features and note ambiguous examples.",
        "project": "Build a text-classification or sentiment-analysis prototype and report precision, recall and examples of incorrect predictions.",
        "resources": [("spaCy Course", "https://course.spacy.io/"), ("Hugging Face NLP Course", "https://huggingface.co/learn/nlp-course")],
    },
    "robotics": {
        "focus": "connecting sensors, actuators, control logic and robot motion",
        "concepts": ["coordinate frames", "sensor feedback", "kinematics", "control and safety limits"],
        "explanation": "A robot receives measurements from sensors, estimates its state, plans an action and commands actuators. Understand coordinate frames and units before combining components. Begin in simulation, enforce velocity and workspace limits, and test emergency-stop behaviour before hardware trials.",
        "example": "A line-following robot reads left and right reflectance sensors. The difference between readings can adjust wheel speeds so the robot returns toward the line.",
        "code": 'error = left_sensor - right_sensor\ncorrection = kp * error\nleft_speed = base_speed - correction\nright_speed = base_speed + correction',
        "exercise": "Draw a block diagram from sensor input to motor output. Identify the measured variable, control error, actuator command and one safety constraint.",
        "project": "Simulate a differential-drive robot that follows a path, logs sensor values and stops when an obstacle enters a defined safety distance.",
        "resources": [("ROS 2 Documentation", "https://docs.ros.org/en/rolling/"), ("Gazebo Tutorials", "https://gazebosim.org/docs/latest/tutorials/")],
    },
    "testing": {
        "focus": "proving software behaviour through repeatable checks and useful defect reports",
        "concepts": ["test levels and test types", "equivalence classes and boundaries", "locators and waits", "assertions and reporting"],
        "explanation": "Start from a requirement and define the expected behaviour. Choose representative valid and invalid inputs, automate stable user journeys, and assert outcomes rather than implementation details. Tests should be independent, repeatable and clear when they fail.",
        "example": "For a login form, test valid credentials, incorrect password, empty fields, locked account and keyboard submission. Each case should state its expected result.",
        "code": 'def test_total_price():\n    items = [10, 15, 5]\n    assert sum(items) == 30',
        "exercise": "Write test cases for a registration form, including boundary values and invalid email input. Mark which cases should be automated first and why.",
        "project": "Create a small automated test suite for a sample web application with UI tests, API checks, test data and a readable execution report.",
        "resources": [("Selenium Documentation", "https://www.selenium.dev/documentation/"), ("pytest Documentation", "https://docs.pytest.org/en/stable/")],
    },
    "mlops": {
        "focus": "making machine-learning experiments reproducible and production models observable",
        "concepts": ["data and model versioning", "experiment tracking", "packaging and serving", "drift and monitoring"],
        "explanation": "An ML system includes data, code, model artefacts and runtime configuration. Track the versions that produced each model, package inference consistently, monitor latency and prediction quality, and define what should happen when data or model behaviour changes.",
        "example": "A deployed churn model can log model version, prediction timestamp and input-quality checks. A monitoring job can compare recent feature distributions with the training baseline and alert on meaningful drift.",
        "code": 'import mlflow\n\nwith mlflow.start_run():\n    mlflow.log_param("model_type", "random_forest")\n    mlflow.log_metric("validation_f1", 0.87)\n    mlflow.log_artifact("metrics.json")',
        "exercise": "Write down the data version, code commit, parameters and metrics needed to reproduce one model experiment.",
        "project": "Package a trained model behind an API, track experiments, containerize the service and log model version and inference latency.",
        "resources": [("MLflow Documentation", "https://mlflow.org/docs/latest/"), ("Kubernetes Documentation", "https://kubernetes.io/docs/home/")],
    },
    "business_intelligence": {
        "focus": "turning business questions into trusted metrics and decision-ready dashboards",
        "concepts": ["KPI definitions", "star-schema modelling", "measures versus columns", "filter context and storytelling"],
        "explanation": "A BI report is only useful when its measures have agreed definitions. Identify the business question, model facts and dimensions, define measures with clear aggregation rules, and design visuals around the decisions users need to make. Check totals against the source system.",
        "example": "A sales dashboard can show revenue, order count and average order value by month and region. A date dimension supports consistent time comparisons and drill-downs.",
        "code": 'Total Revenue = SUM(Sales[Revenue])\nOrder Count = DISTINCTCOUNT(Sales[OrderID])\nAverage Order Value = DIVIDE([Total Revenue], [Order Count])',
        "exercise": "Choose three KPIs for a sample business. Write each KPI's formula, unit, date basis, filters and one question it helps answer.",
        "project": "Build a Power BI or Tableau dashboard with a documented data model, KPI definitions, filters and a short insight narrative.",
        "resources": [("Power BI Learning", "https://learn.microsoft.com/power-bi/learning-catalog/"), ("Tableau Free Training Videos", "https://www.tableau.com/learn/training")],
    },
    "research": {
        "focus": "formulating research questions and validating claims with reproducible experiments",
        "concepts": ["research question and hypothesis", "literature review", "experimental controls", "reproducibility and limitations"],
        "explanation": "A research contribution begins with a specific question and a review of what is already known. Define a baseline and evaluation protocol before running experiments. Record datasets, random seeds, parameters and deviations, then discuss limitations instead of reporting only the best result.",
        "example": "To compare two image classifiers, use the same dataset split and preprocessing, tune each model on validation data, and report final test metrics with the same evaluation method.",
        "code": 'import random\nimport numpy as np\n\nseed = 42\nrandom.seed(seed)\nnp.random.seed(seed)\nprint("Experiment seed:", seed)',
        "exercise": "Read an abstract and write the research question, method, dataset, metric, main result and one limitation in your own words.",
        "project": "Reproduce a small published experiment, document differences from the paper and publish a reproducible notebook with results.",
        "resources": [("Papers with Code", "https://paperswithcode.com/"), ("arXiv", "https://arxiv.org/")],
    },
}


def _select_track(career_title, topic):
    title = topic.lower()
    career_family = CAREER_FAMILY.get(career_title, "programming")

    if any(word in title for word in ("portfolio", "interview", "project", "case study")):
        return "research" if "research" in career_title.lower() else career_family
    if any(word in title for word in ("sql", "database", "mysql", "postgresql", "query", "transaction", "normalization", "indexing")):
        return "database"
    if any(word in title for word in ("python", "java", "c++", "c#", "programming", "scripting", "object-oriented", "data structures", "algorithm", "debugging")):
        return "programming"
    if any(word in title for word in ("statistics", "probability", "linear algebra", "calculus", "mathematics", "optimization")):
        return "data_science" if career_family in ("data_science", "machine_learning", "research") else "data"
    if any(word in title for word in ("pandas", "numpy", "excel", "power bi", "tableau", "dax", "visualization", "data cleaning", "data analysis", "data modeling", "data modelling", "etl", "spark", "warehouse")):
        return "business_intelligence" if career_family == "business_intelligence" else ("data_engineering" if any(w in title for w in ("etl", "spark", "warehouse", "pipeline")) else "data")
    if any(word in title for word in ("machine learning", "regression", "classification", "clustering", "scikit", "model evaluation", "feature", "cross validation", "hyperparameter", "neural", "deep learning")):
        return "machine_learning"
    if any(word in title for word in ("llm", "prompt", "generative", "transformer", "embedding", "vector", "retrieval", "agent", "semantic search")):
        return "generative_ai"
    if any(word in title for word in ("html", "css", "javascript", "react", "dom", "responsive", "frontend", "accessibility")):
        return "frontend"
    if any(word in title for word in ("django", "backend", "api", "http", "authentication", "authorization", "session", "orm", "caching")):
        return "backend"
    if any(word in title for word in ("network", "security", "cryptography", "firewall", "threat", "incident", "vulnerability", "siem", "linux security", "access control")):
        return "security"
    if any(word in title for word in ("cloud", "aws", "azure", "virtualization", "serverless", "storage", "iam")):
        return "cloud"
    if any(word in title for word in ("docker", "kubernetes", "ci/cd", "jenkins", "terraform", "devops", "deployment", "monitoring", "logging")):
        return "devops" if career_family == "devops" else "cloud"
    if any(word in title for word in ("figma", "wireframe", "prototype", "user research", "usability", "design", "typography", "color", "persona", "journey")):
        return "design"
    if any(word in title for word in ("flutter", "dart", "kotlin", "mobile", "widget", "push notification", "firebase")):
        return "mobile"
    if any(word in title for word in ("unity", "unreal", "game", "collision", "level design", "animation", "physics")):
        return "game"
    if any(word in title for word in ("opencv", "image", "vision", "yolo", "object detection", "segmentation")):
        return "computer_vision"
    if any(word in title for word in ("nlp", "text", "token", "bert", "sentiment", "chatbot", "language model", "stemming")):
        return "nlp"
    if any(word in title for word in ("robot", "ros", "kinematics", "actuator", "sensor", "control system", "motion planning")):
        return "robotics"
    if any(word in title for word in ("selenium", "test", "webdriver", "pytest", "bug", "automation")):
        return "testing"
    if any(word in title for word in ("mlflow", "model version", "experiment tracking", "model deployment", "data drift", "ml pipeline")):
        return "mlops"
    if "research" in title or "paper" in title:
        return "research"
    return career_family


def build_topic_guide(career, topic, step_index, total_steps):
    """Return a detailed lesson dictionary for one career roadmap topic."""
    career_title = career["title"]
    track_key = _select_track(career_title, topic)
    track = LESSON_TRACKS.get(track_key, LESSON_TRACKS[CAREER_FAMILY.get(career_title, "programming")])
    stage = "Beginner" if step_index < max(2, total_steps // 3) else ("Intermediate" if step_index < (2 * total_steps // 3) else "Advanced")

    introduction = (
        f"{topic} is part of the {career_title} learning path. "
        f"At this {stage.lower()} stage, focus on {track['focus']}. "
        "Learn the core idea, practise it on a small example, and connect the result to a realistic task in this career."
    )
    explanation = track["explanation"]
    if track_key != CAREER_FAMILY.get(career_title):
        explanation += f" For a {career_title}, use this knowledge as a supporting skill and connect it to the later specialist topics in the roadmap."

    return {
        "career": career,
        "topic": topic,
        "stage": stage,
        "step_number": step_index + 1,
        "total_steps": total_steps,
        "introduction": introduction,
        "explanation": explanation,
        "concepts": track["concepts"],
        "example": track["example"],
        "code_example": track["code"],
        "exercise": track["exercise"],
        "mini_project": track["project"],
        "resources": track["resources"],
    }
