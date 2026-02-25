*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}    https://the-internet.herokuapp.com/upload
${FILE_PATH}    C:/Users/deepa/Downloads/sample-zip-file (5).zip

*** Test Cases ***
File Upload Test
    Open Browser    ${URL}    chrome
    Maximize Browser Window

    Wait Until Element Is Visible    id:file-upload    10s
    Choose File    id:file-upload    ${FILE_PATH}

    Click Button    id:file-submit

    Wait Until Page Contains    File Uploaded!    10s
    Close Browser