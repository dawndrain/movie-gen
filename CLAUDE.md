# CLAUDE.md

Before any film work, read **MOVIE_LESSONS.md**, the playbook, in full. It's short on purpose.
- **playbook_detail/** has one file per playbook section, with the measurements, recipes and
  examples behind its rules. Open the one you need.
- **PROJECT_LOG.md** is the project log: dated postmortems, newest first.

The protocol: lessons learned on a project go into PROJECT_LOG.md as a dated addendum at the top.
When a lesson applies beyond its project, write it as a rule in the right section of
MOVIE_LESSONS.md, and put its detail in the matching playbook_detail/ file. Keep the playbook
readable by a person in one sitting:
- State each rule as what to do.
- Use short paragraphs and lists, and plain sentences.
- Leave project history in the log.
- If a new lesson contradicts a rule, rewrite the rule in place.
MOVIE_LESSONS.md is the only playbook.

Every hand-written generation job (anything not run through a chapter spec) goes through
**gen.py** (`gen.py video` / `image`, or `gen.py run -- <any higgsfield args>`). Pass `--project`
and `--cast` whenever a recurring character is in shot: it then checks each one's anchor is
attached. It also saves the prompt next to the result for the review pages and logs the cost.
