# Tenx Mcp agent rules

## what i did

I used visual studio code for connecting with tenx feedbackanalytics

I defined my rules in `copilot-instructions.md` file to guide my agent to follow cetrain rules

key changes include:
    - added role for the agent
    - added language preference rules
    - added debugging  flow

## what worked
    - the agent correctly identifies my language preference for my test function prompt
    - correctly identifies i needed a backend endpoint and used the language i specified
    - the agent used extensive comments as i specified on my rules

## What Didn’t Work
    - it failed to generate any test cases for the endpoint
    - i forget to mention the tooling so it just told me to run the toolings locally

## insigths gained
    -rules files acts as a guardrail for the agent to follow
    -learning about rules files and defining a well structured rules is as important as the coding