import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    print("Launching Browser....")
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    print("Closing drver....")
    driver.quit()

#*********To generate --html report*****this env. called hooks
#============================================================
from datetime import datetime

# def pytest_configure(config):
#     config._metadata["Project_Name"] = "Online_store_E-commerce"
#     config._metadata["Module_Name"] = "User_end"
#     config._metadata["Tester"] = "kiran_Patil"
#     config._metadata["Generated_On"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")



# @pytest.hookimpl(optionalhook=True)
def pytest_configure(config):
    config.stash['metadata'] = {
        "Project": "E-Comm",
        "Tester": "Kiran Patel",
        "Generated_On":datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }



# Remove unwanted html sections
# =============================
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)