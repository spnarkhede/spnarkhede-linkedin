# Skill: Profile Scoring

## Objective
Assign a consistent six-dimensional score.

## Dimensions

Audience:
How clearly the profile identifies its target audience.

Outcome:
How clearly it communicates measurable results.

Offer:
How clearly it communicates professional expertise.

Proof:
How strong and relevant its supporting evidence is.

Path:
How easy it is for visitors to take the desired action.

Goal:
How well the profile supports the stated goal.

## Scoring Method

Score every dimension from 1 to 10.

Use the detailed scoring rubric in:
config/scoring-rubric.yaml

## Score Bands

1-2: Very weak
3-4: Weak
5-6: Developing
7-8: Strong
9-10: Exceptional

## Calculation

Total = Audience + Outcome + Offer
      + Proof + Path + Goal

Overall = round(Total / 60 * 100)

## Conditions
- Score only the supplied profile.
- Do not award points for suggested improvements.
- Do not substitute follower counts for relevant proof.
- Do not inflate ratings because of prestigious employers.
- Record a reason for every dimension score.

## Multiple Goals
Consider the profile's effectiveness for each goal.
Identify trade-offs.
Determine one defensible combined rating.

## Output
Six scores, overall score, and supporting rationale.
