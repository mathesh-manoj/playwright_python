import pytest

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, playwright):
    return{
            **browser_context_args,
             "color_scheme": "light",
            }


        #13.00832727825919, 80.19394517992805