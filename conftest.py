import pytest

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, playwright):
    return{
            **browser_context_args,
            "viewport":{
               "width":1280,
               "height":720   # 1280 * 720 = 921600
            },
            "device_scale_factor":1,
             "color_scheme": "light"
            }


        #13.00832727825919, 80.19394517992805

def pytest_configure(config):

    config.addinivalue_line(
        "filterwarnings",
        "ignore:Session-scoped fixtures defined as instance methods are deprecated:pytest.PytestRemovedIn10Warning"
    )