import pytest

from pages.socialmedia import socialmedia

@pytest.mark.smoke
def test_contact_us(page):
    social_media_obj = socialmedia(page)
    social_media_obj.socialmediapageclick()