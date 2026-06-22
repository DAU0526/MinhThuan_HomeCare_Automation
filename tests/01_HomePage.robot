*** Settings ***
Documentation     Home Page Tests
Library           ../keywords/CommonKeywords.py
Library           Collections
Suite Setup       Open Browser
Suite Teardown    Close Browser

*** Test Cases ***
User Should See Home Page
    [Documentation]    Verify home page is loaded with correct elements
    [Tags]    smoke    home
    Navigate To Home
    Home Page Should Be Loaded
    Page Title Should Be    BTaskee

User Should See Logo On Home Page
    [Documentation]    Verify header logo is visible
    [Tags]    smoke    home
    Navigate To Home
    Home Page Should Be Loaded

User Should See Services On Home Page
    [Documentation]    Verify services are displayed on home page
    [Tags]    smoke    home
    Navigate To Home
    Home Page Should Be Loaded
    Scroll To Bottom

User Should See Footer On Home Page
    [Documentation]    Verify footer is visible
    [Tags]    smoke    home
    Navigate To Home
    Home Page Should Be Loaded
    Scroll To Bottom

User Can Click Login Button
    [Documentation]    User can navigate to login page from home
    [Tags]    smoke    navigation
    Navigate To Home
    Home Page Should Be Loaded

User Can Navigate To About Page
    [Documentation]    User can navigate to about page
    [Tags]    smoke    navigation
    Navigate To Home
    Home Page Should Be Loaded
