---
layout: students
title: Students
permalink: /pages/students/
---

# Class Roster — English for Information Systems 2026

<p class="subtitle-line">
  {{ site.course.code }} · {{ site.course.title }} · {{ site.course.lecturer }}
</p>

The roster below is generated automatically from `_data/students.yml` in the
[repository](https://github.com/sifsuska/EIS-2026-Fall). Students appear here
after their pull request is validated and merged.

## Lecturer

{% for l in site.data.students.lecturer %}
<div class="teacher-block">
  {% assign photo = '/assets/images/avatars/' | append: l.photo | relative_url %}
  <img class="avatar" src="{{ photo }}" alt="Photo of {{ l.name }}">
  <div class="id-block">
    <div class="name">{{ l.name }}</div>
    <div class="role">{{ l.role }} · GitHub: {{ l.github }}</div>
  </div>
</div>
{% endfor %}

## Students ({{ site.data.students.students | size }})

{% if site.data.students.students.size == 0 %}
<div class="note warn">
  No students enrolled yet. The first students will appear here as soon as they
  add themselves — see the
  <a href="{{ '/pages/contribute/' | relative_url }}">Add Yourself</a> page.
  Rosters update automatically after each merged pull request.
</div>
{% endif %}

<div class="students-list">
{% for s in site.data.students.students %}
  <div class="student-block">
    {% assign photo = '/assets/images/avatars/' | append: s.photo | relative_url %}
    <img class="avatar" src="{{ photo }}" alt="Photo of {{ s.name }}">
    <div class="id-block">
      <div class="name">{{ s.name }}</div>
      <div class="role">
        GitHub: <a href="https://github.com/{{ s.github }}">{{ s.github }}</a>
        {% if s.nim %} · NIM: {{ s.nim }}{% endif %}
      </div>
      {% if s.note %}<div class="role">{{ s.note }}</div>{% endif %}
    </div>
  </div>
{% endfor %}
</div>
