import pytest

from pages.technologies import technologies

@pytest.mark.smoke
def test_ecommerce_development(page):
    ecommerce_obj = technologies(page)
    ecommerce_obj.ecommerce_options_clicking()

@pytest.mark.smoke
def test_mobile_app(page):
    mobile_app_obj = technologies(page)
    mobile_app_obj.mobile_app_options_clicking()

@pytest.mark.smoke
def test_artificial_intelligence(page):
    ai_obj = technologies(page)
    ai_obj.ai_options_clicking()