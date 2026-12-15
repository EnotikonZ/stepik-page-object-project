# Stepik Page Object project

UI tests for the demo store used in the Stepik Selenium course. The page methods and locators live in pages.

Install the dependencies into a Python environment with Chrome available:

    python -m pip install -r requirements.txt

Run the scenarios requested for peer review:

    python -m pytest -v --tb=line --language=en -m need_review

Run the complete suite:

    python -m pytest --language=en

Each test gets a fresh Chrome session. Registered-user scenarios create throwaway accounts on the course's demo store. The offer7 product-name discrepancy and the two deliberately failing message checks are marked as expected failures. The tests do not place orders or enter payment details.
