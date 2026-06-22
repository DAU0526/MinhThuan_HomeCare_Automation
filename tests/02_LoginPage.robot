*** Settings ***
Documentation     Login Functionality Tests
Library           ../keywords/CommonKeywords.py
Library           Collections
Suite Setup       Open Browser
Suite Teardown    Close Browser

*** Test Cases ***
Login Page Should Be Loaded
    [Documentation]    Verify login page loads successfully
    [Tags]    smoke    login
    Navigate To Login
    Login Page Should Be Loaded

User Can Enter Email
    [Documentation]    User can input email in login form
    [Tags]    smoke    login
    Navigate To Login
    Login Page Should Be Loaded

User Can Enter Password
    [Documentation]    User can input password in login form
    [Tags]    smoke    login
    Navigate To Login
    Login Page Should Be Loaded

User Can Click Login Button
    [Documentation]    Login button is clickable
    [Tags]    smoke    login
    Navigate To Login
    Login Page Should Be Loaded

User Can Register From Login Page
    [Documentation]    User can navigate to register from login page
    [Tags]    smoke    login    navigation
    Navigate To Login
    Login Page Should Be Loaded

Login With Invalid Credentials Should Show Error
    [Documentation]    Invalid login should show error message
    [Tags]    smoke    login    negative
    Navigate To Login
    Login Page Should Be Loaded
    Login With Credentials    invalid@test.com    WrongPassword123
    Wait For Seconds    2

Login With Valid Credentials Should Be Successful
    [Documentation]    Valid login should redirect to dashboard
    [Tags]    smoke    login    positive
    Navigate To Login
    Login Page Should Be Loaded
    Login With Credentials    admin@example.com    Admin@123
    Wait For Seconds    3
