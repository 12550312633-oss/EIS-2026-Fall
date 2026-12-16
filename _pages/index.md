---
layout: default
title: Home
permalink: /
---

<div class="hero">
  <h1>{{ site.course.title }}</h1>
  <p class="subtitle-line">
    {{ site.course.code }} · {{ site.course.credits }} · {{ site.course.semester }}
  </p>
  <p>
    {{ site.course.department }}, {{ site.course.faculty }}<br>
    {{ site.course.institution }}
  </p>
  <p>
    <strong>Lecturer:</strong> {{ site.course.lecturer }} ·
    <a href="mailto:{{ site.course.contact }}">{{ site.course.contact }}</a>
  </p>
</div>

<div class="card-grid">
  <a class="card" href="{{ '/pages/curriculum/' | relative_url }}">
    <h3>📋 Curriculum</h3>
    <p>Course learning outcomes, topics, and assessment breakdown.</p>
  </a>
  <a class="card" href="{{ '/pages/rps/' | relative_url }}">
    <h3>🗓️ RPS</h3>
    <p>Rencana Pembelajaran Semester — week-by-week learning plan (OBE).</p>
  </a>
  <a class="card" href="{{ '/pages/obe/' | relative_url }}">
    <h3>🎯 OBE</h3>
    <p>Outcome-Based Education: CLO–PLO mapping and assessment rubric.</p>
  </a>
  <a class="card" href="{{ '/pages/schedule/' | relative_url }}">
    <h3>📅 Class Schedule</h3>
    <p>16-week semester timetable. Week 8 = Midterm, Week 16 = Final.</p>
  </a>
  <a class="card" href="{{ '/pages/course-materials/' | relative_url }}">
    <h3>📚 Course Materials</h3>
    <p>Textbook, slide decks, references, and course browsing.</p>
  </a>
  <a class="card" href="{{ '/pages/students/' | relative_url }}">
    <h3>👥 Students</h3>
    <p>Class roster — lecturers and enrolled students with photos.</p>
  </a>
  <a class="card" href="{{ '/pages/contribute/' | relative_url }}">
    <h3>➕ Add Yourself</h3>
    <p>Fork, add your name + photo (256×256 PNG), open a PR — auto-merged.</p>
  </a>
</div>

<div class="note">
  <strong>Announcement board.</strong> This site is a living document — students add
  themselves via pull request and the roster is merged automatically by a bot.
  Check the <a href="{{ '/pages/contribute/' | relative_url }}">Add Yourself</a> page for instructions.
</div>
