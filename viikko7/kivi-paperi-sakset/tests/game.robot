*** Settings ***
Library           Browser
Library           TestServer.py
Suite Setup       Start Game And Browser
Suite Teardown    Stop Game And Browser
Test Setup        Open Fresh Game
Test Teardown     Close Context

*** Test Cases ***
Basic AI Plays Successive Rounds And Score Accumulates
    Valitse Siirto    s
    Get Text    id=viesti    ==    Voitit kierroksen!
    Get Text    id=siirrot    ==    Sinä: Sakset · Tekoäly: Paperi
    Pisteet Ovat    1    0    0

    Valitse Siirto    s
    Get Text    id=viesti    ==    Tasapeli!
    Get Text    id=siirrot    ==    Sinä: Sakset · Tekoäly: Sakset
    Pisteet Ovat    1    0    1

Improved AI Remembers Previous Moves
    Select Options By    id=tila    value    c
    FOR    ${kierros}    IN RANGE    1    3
        Valitse Siirto    k
        ${tasapelit}=    Convert To String    ${kierros}
        Pisteet Ovat    0    0    ${tasapelit}
    END

    Valitse Siirto    k
    Get Text    id=viesti    ==    Tekoäly voitti kierroksen!
    Get Text    id=siirrot    ==    Sinä: Kivi · Tekoäly: Paperi
    Pisteet Ovat    0    1    2

Two Players Reveal Their Moves Only After Both Choose
    Select Options By    id=tila    value    a
    Get Text    id=viesti    ==    Pelaaja 1, valitse siirtosi
    Valitse Siirto    k
    Get Text    id=viesti    ==    Pelaaja 2, valitse siirtosi
    Wait For Elements State    id=siirrot    hidden
    Pisteet Ovat    0    0    0

    Valitse Siirto    s
    Get Text    id=viesti    ==    Pelaaja 1 voitti!
    Get Text    id=siirrot    contains    Pelaaja 1: Kivi · Pelaaja 2: Sakset
    Pisteet Ovat    1    0    0

Two Player Match Ends At Three Wins With Two Win Lead And New Game Re-Enables Moves
    Select Options By    id=tila    value    a
    FOR    ${kierros}    IN RANGE    1    3
        Valitse Siirto    k
        Valitse Siirto    s
        ${voitot}=    Convert To String    ${kierros}
        Pisteet Ovat    ${voitot}    0    0
    END

    Valitse Siirto    k
    Click    css=button[data-siirto="s"]
    Get Text    id=viesti    ==    Pelaaja 1 voitti pelin!
    Pisteet Ovat    3    0    0
    FOR    ${siirto}    IN    k    p    s
        Wait For Elements State    css=button[data-siirto="${siirto}"]    disabled
    END

    Click    id=uusi
    FOR    ${siirto}    IN    k    p    s
        Wait For Elements State    css=button[data-siirto="${siirto}"]    enabled
    END
    Get Text    id=viesti    ==    Pelaaja 1, valitse siirtosi
    Pisteet Ovat    0    0    0

Match Requires Two Win Lead Beyond Three Wins
    Select Options By    id=tila    value    a
    FOR    ${kierros}    IN RANGE    1    3
        Valitse Siirto    k
        Valitse Siirto    s
        Valitse Siirto    s
        Valitse Siirto    k
    END
    Pisteet Ovat    2    2    0

    Valitse Siirto    k
    Valitse Siirto    s
    Get Text    id=viesti    ==    Pelaaja 1 voitti!
    Pisteet Ovat    3    2    0
    FOR    ${siirto}    IN    k    p    s
        Wait For Elements State    css=button[data-siirto="${siirto}"]    enabled
    END

    Valitse Siirto    k
    Click    css=button[data-siirto="s"]
    Get Text    id=viesti    ==    Pelaaja 1 voitti pelin!
    Pisteet Ovat    4    2    0
    FOR    ${siirto}    IN    k    p    s
        Wait For Elements State    css=button[data-siirto="${siirto}"]    disabled
    END

Player Two Wins Match With Two Win Lead
    Select Options By    id=tila    value    a
    Valitse Siirto    k
    Valitse Siirto    s
    FOR    ${kierros}    IN RANGE    1    3
        Valitse Siirto    s
        Valitse Siirto    k
    END
    Pisteet Ovat    1    2    0

    Valitse Siirto    s
    Click    css=button[data-siirto="k"]
    Get Text    id=viesti    ==    Pelaaja 2 voitti pelin!
    Pisteet Ovat    1    3    0
    FOR    ${siirto}    IN    k    p    s
        Wait For Elements State    css=button[data-siirto="${siirto}"]    disabled
    END

New Game Resets The Score And The AI
    Valitse Siirto    s
    Pisteet Ovat    1    0    0
    Click    id=uusi
    Wait For Elements State    css=button[data-siirto="s"]    enabled
    Get Text    id=viesti    ==    Valitse siirtosi
    Wait For Elements State    id=siirrot    hidden
    Pisteet Ovat    0    0    0

    Valitse Siirto    s
    Get Text    id=siirrot    ==    Sinä: Sakset · Tekoäly: Paperi
    Pisteet Ovat    1    0    0

Round History Lists Played Rounds And Clears On New Game
    Wait For Elements State    id=historia-alue    hidden
    Valitse Siirto    s
    Valitse Siirto    s
    Wait For Elements State    id=historia-alue    visible
    Get Element Count    css=#historia li    ==    2
    Get Text    css=#historia li:nth-child(1)    ==    Sinä: Sakset · Tekoäly: Paperi — Voitit kierroksen!
    Get Text    css=#historia li:nth-child(2)    ==    Sinä: Sakset · Tekoäly: Sakset — Tasapeli!

    Click    id=uusi
    Wait For Elements State    id=historia-alue    hidden
    Get Element Count    css=#historia li    ==    0

*** Keywords ***
Start Game And Browser
    ${osoite}=    Start Test Server
    VAR    ${OSOITE}    ${osoite}    scope=SUITE
    New Browser    chromium    headless=${TRUE}

Stop Game And Browser
    TRY
        Close Browser
    FINALLY
        Stop Test Server
    END

Open Fresh Game
    New Context
    New Page    ${OSOITE}

Valitse Siirto
    [Arguments]    ${siirto}
    ${nappi}=    Set Variable    css=button[data-siirto="${siirto}"]
    Click    ${nappi}
    Wait For Elements State    ${nappi}    enabled

Pisteet Ovat
    [Arguments]    ${eka}    ${toka}    ${tasapelit}
    Get Text    id=eka-pisteet    ==    ${eka}
    Get Text    id=toka-pisteet    ==    ${toka}
    Get Text    id=tasapelit    ==    ${tasapelit}
