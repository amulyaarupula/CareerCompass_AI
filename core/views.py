
import re
import fitz
import pytesseract

from PIL import Image
from io import BytesIO

from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import Http404
from django.utils.text import slugify

from .models import StudentProfile
from .services import (
    CAREERS,
    COMPLETE_ROADMAPS,
    recommend_careers,
    extract_skills,
    clean_skills,
)
from .services import (
    CAREERS,
    COMPLETE_ROADMAPS,
    recommend_careers,
    extract_skills,
    extract_interests,
    clean_skills,
)
from .services import (
    CAREERS,
    COMPLETE_ROADMAPS,
    recommend_careers,
    extract_skills,
    extract_interests,
    extract_profile_details,
    clean_skills,
)
from .learning_content import build_topic_guide


# --------------------------------------------------
# TESSERACT CONFIGURATION
# --------------------------------------------------

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


# --------------------------------------------------
# GET STUDENT PROFILE
# --------------------------------------------------

def get_profile():

    profile = StudentProfile.objects.order_by(
        "-updated_at"
    ).first()

    if not profile:
        profile = StudentProfile.objects.create(
            name="Your Name",
            skills="",
            interests="Artificial Intelligence"
        )

    return profile


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

def dashboard(request):

    p = get_profile()

    recs = recommend_careers(
        p.skills,
        p.interests
    )

    return render(
        request,
        "core/dashboard.html",
        {
            "profile": p,
            "top_careers": recs[:3],
            "skill_count": len(clean_skills(p.skills)),
        }
    )


# --------------------------------------------------
# STUDENT PROFILE
# --------------------------------------------------

def profile(request):

    p = get_profile()

    if request.method == "POST":

        p.name = request.POST.get(
            "name", "Student"
        ).strip() or "Student"

        p.degree = request.POST.get(
            "degree", "B.Tech"
        )

        p.branch = request.POST.get(
            "branch", "Computer Science"
        )

        p.year = request.POST.get(
            "year", "2nd Year"
        )

        p.interests = request.POST.get(
            "interests", ""
        )

        p.skills = request.POST.get(
            "skills", ""
        )

        p.save()

        messages.success(
            request,
            "Your profile has been updated successfully."
        )

        return redirect("profile")

    return render(
        request,
        "core/profile.html",
        {"profile": p}
    )


# --------------------------------------------------
# PDF TEXT EXTRACTION USING OCR
# --------------------------------------------------

def extract_pdf_text(pdf_bytes):

    doc = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    extracted_pages = []
    ocr_pages = 0

    try:

        for page_number, page in enumerate(doc):

            page_text = page.get_text(
                "text"
            ).strip()

            if len(page_text) < 100:

                print(
                    f"OCR processing page {page_number + 1}"
                )

                pix = page.get_pixmap(
                    matrix=fitz.Matrix(3, 3),
                    alpha=False
                )

                image = Image.open(
                    BytesIO(pix.tobytes("png"))
                )

                ocr_text = pytesseract.image_to_string(
                    image,
                    lang="eng",
                    config="--psm 3"
                )

                if len(ocr_text.strip()) > len(page_text):
                    page_text = ocr_text.strip()

                ocr_pages += 1

            extracted_pages.append(page_text)

    finally:
        doc.close()

    return "\n".join(extracted_pages), ocr_pages


# --------------------------------------------------
# RESUME UPLOAD
# --------------------------------------------------

def resume(request):

    p = get_profile()

    if request.method == "POST":

        uploaded = request.FILES.get("resume")

        if not uploaded:
            messages.error(request, "Please select a resume PDF first.")
            return redirect("resume")

        if not uploaded.name.lower().endswith(".pdf"):
            messages.error(request, "Please upload a PDF file.")
            return redirect("resume")

        try:
            pdf_bytes = uploaded.read()

            if not pdf_bytes:
                messages.error(request, "The uploaded PDF file is empty.")
                return redirect("resume")

            extracted_text, ocr_pages = extract_pdf_text(pdf_bytes)

            if not extracted_text.strip():
                messages.warning(
                    request,
                    "PDF uploaded, but no readable text was detected."
                )
                return redirect("resume")

            # Extract details from the new resume
            found_skills = extract_skills(extracted_text)
            found_interests = extract_interests(extracted_text)
            found_details = extract_profile_details(extracted_text)

            # Update profile details only when detected
            if found_details.get("name"):
                p.name = found_details["name"]

            if found_details.get("degree"):
                p.degree = found_details["degree"]

            if found_details.get("branch"):
                p.branch = found_details["branch"]

            if found_details.get("year"):
                p.year = found_details["year"]

            # Replace previous resume-derived information
            uploaded.seek(0)
            p.resume = uploaded
            p.resume_text = extracted_text

            p.skills = ", ".join(found_skills)

            if found_interests:
                p.interests = ", ".join(found_interests)

            p.save()

            print("\n---------- RESUME REPORT ----------")
            print("Extracted characters:", len(extracted_text))
            print("OCR pages:", ocr_pages)
            print("New skills:", found_skills)
            print("New interests:", found_interests)
            print("-----------------------------------\n")

            messages.success(
                request,
                "Resume processed successfully! "
                f"Detected {len(found_skills)} skills and "
                f"{len(found_interests)} interests. "
                "Your profile has been updated."
            )

        except Exception as exc:
            print("RESUME PROCESSING ERROR:", repr(exc))

            messages.error(
                request,
                "Resume processing failed. "
                "Please check the server terminal."
            )

        return redirect("resume")

    return render(
        request,
        "core/resume.html",
        {"profile": p}
    )


def extract_profile_details(text):

    if not text:
        return {}

    text = str(text)

    details = {}

    # Extract name from the first non-empty line
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    if lines:
        first_line = lines[0]

        if (
            len(first_line.split()) <= 4
            and re.match(r"^[A-Za-z ]+$", first_line)
        ):
            details["name"] = first_line.title()

    # Extract degree
    degree_match = re.search(
        r"\b(B\.?\s*Tech|B\.?\s*E|B\.?\s*Sc|M\.?\s*Tech|M\.?\s*Sc)\b",
        text,
        re.IGNORECASE
    )

    if degree_match:
        details["degree"] = degree_match.group(1).replace(" ", "").upper()

    # Extract branch
    branch_patterns = [
        (r"artificial intelligence\s*(?:and|&)\s*machine learning", "Artificial Intelligence and Machine Learning"),
        (r"computer science\s*(?:and|&)\s*engineering", "Computer Science and Engineering"),
        (r"information technology", "Information Technology"),
        (r"electronics\s*(?:and|&)\s*communication", "Electronics and Communication Engineering"),
    ]

    for pattern, branch in branch_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            details["branch"] = branch
            break

    # Extract year
    year_match = re.search(
        r"(?:currently\s+pursuing\s+)?(1st|2nd|3rd|4th)\s+year",
        text,
        re.IGNORECASE
    )

    if year_match:
        details["year"] = year_match.group(1) + " Year"

    return details


# --------------------------------------------------
# CAREER RECOMMENDATIONS
# --------------------------------------------------

def careers(request):

    p = get_profile()

    recommendations = recommend_careers(
        p.skills,
        p.interests
    )

    return render(
        request,
        "core/careers.html",
        {
            "profile": p,
            "careers": recommendations,
        }
    )


# --------------------------------------------------
# LEARNING ROADMAP
# --------------------------------------------------

def roadmap(request):

    p = get_profile()

    recommendations = recommend_careers(
        p.skills,
        p.interests
    )

    # Career Discovery passes the selected title through ?career=...
    # Resolve it against the fixed career database instead of silently
    # opening the first recommendation every time.
    requested_title = request.GET.get("career", "").strip()
    chosen = None

    if requested_title:
        chosen = next(
            (career for career in CAREERS
             if career["title"].casefold() == requested_title.casefold()),
            None
        )

        if chosen is None:
            raise Http404("The selected career roadmap was not found.")
    elif recommendations:
        chosen = recommendations[0]

    if chosen:
        # Use the full ordered roadmap, not the short starter preview.
        steps = COMPLETE_ROADMAPS.get(chosen["title"], chosen.get("starter", []))
        career_slug = slugify(chosen["title"])
    else:
        steps = []
        career_slug = ""

    return render(
        request,
        "core/roadmap.html",
        {
            "profile": p,
            "career": chosen,
            "steps": steps,
            "career_slug": career_slug,
        }
    )


# --------------------------------------------------
# INDIVIDUAL TOPIC LEARNING PAGE
# --------------------------------------------------

def topic_detail(request, career_slug, step_index):

    p = get_profile()

    chosen = next(
        (career for career in CAREERS
         if slugify(career["title"]) == career_slug),
        None
    )

    if chosen is None:
        raise Http404("Career roadmap not found.")

    steps = COMPLETE_ROADMAPS.get(
        chosen["title"], chosen.get("starter", [])
    )

    if step_index < 0 or step_index >= len(steps):
        raise Http404("Learning topic not found.")

    topic = steps[step_index]
    lesson = build_topic_guide(
        chosen,
        topic,
        step_index,
        len(steps)
    )

    lesson["previous_index"] = step_index - 1 if step_index > 0 else None
    lesson["next_index"] = step_index + 1 if step_index < len(steps) - 1 else None
    lesson["career_slug"] = career_slug

    return render(
        request,
        "core/topic_detail.html",
        {
            "profile": p,
            "lesson": lesson,
            "career": chosen,
            "steps": steps,
        }
    )



# --------------------------------------------------
# JOB MATCHING
# --------------------------------------------------

def jobs(request):
    import json
    from pathlib import Path
    from urllib.request import Request, urlopen

    from django.conf import settings

    p = get_profile()
    user_skills = set(clean_skills(p.skills))

    api_url = (
        "https://mcp.youth4work.com/"
        "api/v1/public/tools/search_jobs"
    )

    # Store last successful live jobs
    cache_file = Path(settings.BASE_DIR) / "job_results_cache.json"

    jobs_list = []
    job_error = ""
    job_source = "demo"

    recommendations = recommend_careers(
        p.skills, p.interests
    )

    search_queries = []

    for career in recommendations[:3]:
        title = career.get("title", "").strip()
        if title:
            search_queries.append(title)

    search_queries.extend(sorted(user_skills)[:5])
    search_queries.extend(["internship", "fresher"])

    search_queries = list(dict.fromkeys(search_queries))

    unique_jobs = {}
    successful_searches = 0

    # STEP 1: Fetch live jobs
    for query in search_queries:
        try:
            payload = {
                "query": query,
                "page": 1,
            }

            req = Request(
                api_url,
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "Content-Type": "application/json"
                },
                method="POST",
            )

            with urlopen(req, timeout=10) as response:
                data = json.loads(
                    response.read().decode("utf-8")
                )

            successful_searches += 1

            for item in data.get("results", []):
                raw_skills = item.get("skills", "")

                if isinstance(raw_skills, list):
                    raw_skills = ", ".join(
                        str(s) for s in raw_skills
                    )

                job_skills = clean_skills(raw_skills)
                matched = user_skills & set(job_skills)

                score = (
                    round(
                        len(matched) / len(user_skills) * 100
                    )
                    if user_skills else 0
                )

                job_id = item.get("id")
                job_url = item.get("url", "")

                key = (
                    job_id
                    or job_url
                    or item.get("title")
                )

                if not key:
                    continue

                unique_jobs[str(key)] = {
                    "id": job_id,
                    "title": item.get(
                        "title", "Job Opportunity"
                    ),
                    "company": item.get(
                        "company", "Company not specified"
                    ),
                    "skills": job_skills,
                    "matched": sorted(matched),
                    "score": score,
                    "type": (
                        item.get("type") or "Job"
                    ).replace("-", " ").title(),
                    "location": item.get("city", "India"),
                    "experience": item.get(
                        "experienceYears", ""
                    ),
                    "salary": item.get(
                        "salaryLakhsPerYear", ""
                    ),
                    "posted": item.get("posted", ""),
                    "url": job_url,
                }

        except Exception as exc:
            print(
                f"JOB SEARCH FAILED ({query}): {repr(exc)}"
            )

    # STEP 2: Use fresh live results
    if unique_jobs:

        jobs_list = list(unique_jobs.values())
        job_source = "live"

        # Save successful results for future use
        try:
            with open(
                cache_file,
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    jobs_list,
                    file,
                    ensure_ascii=False,
                    indent=2
                )
        except Exception as exc:
            print("JOB CACHE SAVE ERROR:", repr(exc))

        if successful_searches < len(search_queries):
            job_error = (
                "Some searches were unavailable. "
                "Showing available live results."
            )

    else:

        # STEP 3: Load previous successful results
        try:
            if cache_file.exists():
                with open(
                    cache_file,
                    "r",
                    encoding="utf-8"
                ) as file:
                    cached_jobs = json.load(file)

                if isinstance(cached_jobs, list):
                    jobs_list = cached_jobs
                    job_source = "cached"

        except Exception as exc:
            print("JOB CACHE READ ERROR:", repr(exc))

        # STEP 4: Backup demo jobs if cache is empty
        if not jobs_list:

            demo_jobs = [
                {
                    "title": "Python Developer Intern",
                    "company": "Demo Company",
                    "skills": [
                        "python", "sql", "git",
                        "problem solving"
                    ],
                    "type": "Internship",
                    "location": "India",
                    "experience": "Fresher",
                },
                {
                    "title": "Web Development Intern",
                    "company": "Demo Company",
                    "skills": [
                        "html", "css", "javascript",
                        "python"
                    ],
                    "type": "Internship",
                    "location": "India",
                    "experience": "Fresher",
                },
                {
                    "title": "Java Developer Trainee",
                    "company": "Demo Company",
                    "skills": [
                        "java", "oops", "sql",
                        "problem solving"
                    ],
                    "type": "Full Time",
                    "location": "India",
                    "experience": "Fresher",
                },
                {
                    "title": "SQL Developer Intern",
                    "company": "Demo Company",
                    "skills": [
                        "sql", "mysql",
                        "database management"
                    ],
                    "type": "Internship",
                    "location": "India",
                    "experience": "Fresher",
                },
                {
                    "title": "Software Testing Intern",
                    "company": "Demo Company",
                    "skills": [
                        "python", "software testing",
                        "problem solving"
                    ],
                    "type": "Internship",
                    "location": "India",
                    "experience": "Fresher",
                },
            ]

            for index, item in enumerate(demo_jobs):

                job_skills = item["skills"]
                matched = user_skills & set(job_skills)

                score = (
                    round(
                        len(matched) / len(user_skills) * 100
                    )
                    if user_skills else 0
                )

                jobs_list.append({
                    "id": f"demo-{index}",
                    "title": item["title"],
                    "company": item["company"],
                    "skills": job_skills,
                    "matched": sorted(matched),
                    "score": score,
                    "type": item["type"],
                    "location": item["location"],
                    "experience": item["experience"],
                    "salary": "",
                    "posted": "",
                    "url": "",
                })

            job_source = "demo"

        if job_source == "cached":
            job_error = (
                "Live jobs are temporarily unavailable. "
                "Showing previously saved job results."
            )
        else:
            job_error = (
                "Live jobs are temporarily unavailable. "
                "Showing sample demo opportunities."
            )

    # STEP 5: Sort by skill matching score
    jobs_list.sort(
        key=lambda job: job.get("score", 0),
        reverse=True
    )

    return render(
        request,
        "core/jobs.html",
        {
            "profile": p,
            "jobs": jobs_list,
            "job_error": job_error,
            "job_source": job_source,
        }
    )