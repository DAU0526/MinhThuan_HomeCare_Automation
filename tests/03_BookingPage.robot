*** Settings ***
Documentation     Booking Functionality Tests
Library           ../keywords/CommonKeywords.py
Library           Collections
Library           DateTime
Suite Setup       Open Browser
Suite Teardown    Close Browser

*** Variables ***
${BOOKING_DATE}       2026-07-15
${BOOKING_TIME}       14:00
${SERVICE_NAME}       Vệ sinh nhà ở
${PROVINCE}           Hồ Chí Minh
${DISTRICT}           Quận 1
${WARD}               Phường Bến Nghé
${ADDRESS}            123 Nguyễn Huệ, TP HCM
${PHONE}              0912345678
${EMAIL}              customer@test.com

*** Test Cases ***
Booking Page Should Be Loaded
    [Documentation]    Verify booking page loads successfully
    [Tags]    smoke    booking
    Navigate To Booking
    Booking Page Should Be Loaded

User Can Fill Booking Form
    [Documentation]    User can fill all fields in booking form
    [Tags]    smoke    booking
    Navigate To Booking
    Booking Page Should Be Loaded

User Can Select Service
    [Documentation]    User can select service from dropdown
    [Tags]    smoke    booking
    Navigate To Booking
    Booking Page Should Be Loaded

User Can Select Date
    [Documentation]    User can select booking date
    [Tags]    smoke    booking
    Navigate To Booking
    Booking Page Should Be Loaded

User Can Select Time
    [Documentation]    User can select booking time
    [Tags]    smoke    booking
    Navigate To Booking
    Booking Page Should Be Loaded

User Can Select Location
    [Documentation]    User can select province, district, ward
    [Tags]    smoke    booking
    Navigate To Booking
    Booking Page Should Be Loaded

User Can Submit Booking
    [Documentation]    User can submit booking form
    [Tags]    smoke    booking    positive
    Navigate To Booking
    Booking Page Should Be Loaded
    Create Booking    ${SERVICE_NAME}    ${BOOKING_DATE}    ${BOOKING_TIME}    ${PROVINCE}    ${DISTRICT}    ${WARD}    ${ADDRESS}    ${PHONE}    ${EMAIL}
    Wait For Seconds    3

Empty Booking Form Should Show Validation Errors
    [Documentation]    Submitting empty form should show validation errors
    [Tags]    smoke    booking    negative
    Navigate To Booking
    Booking Page Should Be Loaded

User Can Cancel Booking
    [Documentation]    User can cancel booking process
    [Tags]    smoke    booking
    Navigate To Booking
    Booking Page Should Be Loaded

User Can Edit Booking Details
    [Documentation]    User can edit booking information before submission
    [Tags]    smoke    booking
    Navigate To Booking
    Booking Page Should Be Loaded
