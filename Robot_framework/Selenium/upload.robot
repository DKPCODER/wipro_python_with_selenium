*** Settings ***
Library    SeleniumLibrary
Library    OperatingSystem

*** Variables ***
${url}        https://the-internet.herokuapp.com/upload
${file_path}  C:/Users/deepa/Downloads/sample-zip-file (5).zip

*** Test Cases ***
Verify File Upload
    Open Browser    ${url}    chrome
    Sleep    3s

    Maximize Browser Window
    Sleep    3s

    File Should Exist    ${file_path}
    Sleep    3s

    Choose File    id=file-upload    ${file_path}
    Sleep    3s

    Click Button    id=file-submit
    Sleep    3s

    Page Should Contain    File Uploaded!
    Sleep    3s

    Page Should Contain    sample-zip-file (5).zip
    Sleep    3s

    Close Browser