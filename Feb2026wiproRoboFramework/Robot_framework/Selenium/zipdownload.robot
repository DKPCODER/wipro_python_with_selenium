*** Settings ***
Library    SeleniumLibrary
Library    OperatingSystem

*** Variables ***
${url}        https://the-internet.herokuapp.com/download
${browser}    chrome
${download}   %deepa/Downloads
${file}       sample-zip-file.zip

*** Test Cases ***
Verify File Download
    Open Browser    ${url}    ${browser}
    Maximize Browser Window


    Wait Until Element Is Visible    xpath://a[normalize-space()='sample-zip-file.zip']

    Click Element    xpath://a[normalize-space()='sample-zip-file.zip']

    Wait Until Keyword Succeeds    20s    2s
    ...    File Should Exist    ${download}/${file}

    Close Browser
