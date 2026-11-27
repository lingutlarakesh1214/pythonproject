*** Settings ***
Library    SeleniumLibrary
 
*** Variables ***
${URL}    https://www.google.com
${BROWSER}    Chrome
 
*** Test Cases ***
Verify Login Functionality
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    #Input Text    id=ti6dpd    Robot Framework
    #Click Button    name=btnK
    #Page Should Contain    Robot Framework
    #Close Browser