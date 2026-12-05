import pytest

from pages.contact_us import contact_us

@pytest.mark.smoke
def test_contact_us(page):
    contact_us_obj = contact_us(page)
    contact_us_obj.fill_contact_form()