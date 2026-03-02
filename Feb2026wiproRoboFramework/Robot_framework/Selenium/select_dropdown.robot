*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}        https://rahulshettyacademy.com/AutomationPractice/
${browser}      chrome

*** Test Cases ***
Verify Drop Downs
    Open Browser    ${url}    ${browser}
    Maximize Browser Window
    Wait Until Element Is Visible    id=dropdown-class-example

    # Get all dropdown options
    @{labels}=    Get Selected List Labels    id=dropdown-class-example
    Log    All Options: ${labels}

    # Select by visible text
    Select From List By Label    id=dropdown-class-example    Option3
    Sleep    2s

    # Select by index (Index starts from 0)
    Select From List By Index    id=dropdown-class-example    2
    Sleep    2s

    # Select by value
    Select From List By Value    id=dropdown-class-example    option1
    Sleep    2s

    # Verify selected option
    ${selected}=    Get Selected List Label    id=dropdown-class-example
    Log    Selected Option: ${selected}

    Close Browser
