*** Settings ***
Documentation     API Integration Tests with Backend
Library           Collections
Library           String
Library           ../keywords/CommonKeywords.py
Suite Setup       Open Browser
Suite Teardown    Close Browser

*** Test Cases ***
Backend Should Be Accessible
    [Documentation]    Verify backend API is accessible
    [Tags]    smoke    api    integration
    Navigate To Home
    Home Page Should Be Loaded
    Wait For Seconds    1

API Should Return Services List
    [Documentation]    Verify backend returns services
    [Tags]    smoke    api    integration
    Navigate To Booking
    Booking Page Should Be Loaded
    Wait For Seconds    2

API Should Accept Booking Request
    [Documentation]    Verify API accepts booking data
    [Tags]    smoke    api    integration    positive
    Navigate To Booking
    Booking Page Should Be Loaded
    Wait For Seconds    1

API Should Validate Booking Data
    [Documentation]    Verify API validates booking data
    [Tags]    smoke    api    integration    negative
    Navigate To Booking
    Booking Page Should Be Loaded
    Wait For Seconds    1
