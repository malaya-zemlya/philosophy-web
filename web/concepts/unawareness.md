---
id: concept-unawareness
type: concept
title: Unknown unknowns (unawareness)
headword: Unknown unknowns
author: generic
status: asserted
tags: [epistemology, decision-theory, bayesian, learning, unawareness]
uses_concept: [concept-bayesian-inference]
style: encyclopedia
created: 2026-12-10
---

*Unknown unknowns* are possibilities that a person has not merely failed to rule in or out, but has
never conceived of at all. In decision theory and formal epistemology the condition is called
*unawareness*. It differs from ordinary uncertainty. Someone uncertain whether it will rain has the
possibility of rain in view and is unsure how likely it is. Someone unaware of a possibility has no
attitude towards it, because it is not among the options they are reasoning about.

The phrase was made famous by the United States Secretary of Defense Donald Rumsfeld at a press briefing
in 2002: "there are known knowns; there are things we know we know. We also know there are known
unknowns; that is to say we know there are some things we do not know. But there are also unknown
unknowns -- the ones we don't know we don't know" ([rumsfeld-2002](../sources/rumsfeld-2002.md)). The idea is much older.
David Deutsch ([2011](../sources/deutsch-2011.md)) argues that the growth of knowledge cannot be predicted in
principle, because to predict a future idea would be to have it already.

### Two grades of unawareness

Katie Steele and H. Orri Stefánsson ([2021](../sources/steele-stefansson-2021.md)) draw a useful distinction.
An agent is *unaware of their unawareness* when they do not suspect that anything is missing from
their picture. They are *aware of their unawareness* when they suspect that there are possibilities
they have not yet thought of, without knowing what they are. A sensible investor might reason: "Every
plan I have made has met some setback I did not foresee, so I should expect one here." That investor
knows that unknown unknowns exist, though not what they are.

They also distinguish two ways awareness can grow. In *expansion* a genuinely new possibility is
added alongside the old ones, as when a detective realises that a suspect no one had considered could
have committed the crime. In *refinement* an old possibility is split more finely, as when "the patient
has the disease" divides into two strains with different prognoses.

### The problem for theories of learning

Unawareness is a problem for any theory that models learning as revising beliefs over a fixed space of
possibilities. The clearest case is [bayesian-inference](bayesian-inference.md). Its rule, *conditionalization*,
moves probability among hypotheses already on the list in the light of evidence. It has no step for
adding a hypothesis to the list, and so it is silent at exactly the moments that matter most in the
growth of knowledge: when a scientist first conceives a new theory, or a learner first acquires a new
concept ([conditionalization-cannot-model-awareness-growth](../claims/conditionalization-cannot-model-awareness-growth.md)). John Earman
([1992](../sources/earman-1992.md)) called this the *problem of new theory*
([problem-of-new-theory](problem-of-new-theory.md)).

Several responses have been proposed. Abner Shimony ([1970](../sources/shimony-1970.md)) recommended keeping
some probability for a *catch-all*, the hypothesis that none of the theories yet thought of is right.
The catch-all leaves room for surprise but has no content of its own, so it is unclear how evidence
could bear on it. Even when its average likelihood is known, updating it observation by observation lets
it fall behind the unknown possibilities it stands for ([averaged-catch-all-self-dilution](../claims/averaged-catch-all-self-dilution.md)). Sylvia Wenmackers and Jan-Willem Romeijn ([2016](../sources/wenmackers-romeijn-2016.md))
model a new theory as carved out of the catch-all, with the ratios among the old theories kept fixed.
In economics, Edi Karni and Marie-Louise Vierø ([2013](../sources/karni-viero-2013.md)) proposed
*reverse Bayesianism*, which likewise holds that becoming aware of new possibilities should leave the
relative probabilities of the old ones unchanged. Richard Bradley ([2017](../sources/bradley-2017.md))
defends a similar principle. Steele and Stefánsson argue that no such rule holds in general: learning
that a new possibility exists can itself be evidence that bears on the old ones. On the other side,
Chloé de Canson ([2024](../sources/de-canson-2024.md)) argues that orthodox Bayesianism can accommodate
awareness growth after all. On her *refinement view*, every growth of awareness, even the arrival of a
wholly new possibility, splits an existing catch-all into the new possibility and a smaller catch-all:
a reader who becomes aware of story collections divides "some other kind of book" into "a book of
stories" and "something else still". Awareness growth is then an increase in the agent's power to
discriminate between possibilities, and catch-all propositions are not the defect they are often taken
to be.

The difficulty is not confined to Bayesianism. Belief-revision theory, statistical learning and
machine learning all work within a fixed space of hypotheses or features. Each faces the same question
of how a system comes to entertain what it could not previously represent.

### Unknown unknowns and Mary

Frank Jackson's ([1982](../sources/jackson-1982.md)) [knowledge-argument](knowledge-argument.md) imagines Mary, a scientist who knows every physical fact
about colour vision but has never seen colour. One reading of her case makes it an instance of
unawareness. If entertaining the thought "red looks *like this*" requires a concept that only seeing
red provides, then before her release Mary cannot even pose the question her experience answers. What
she gains is then a change in the possibilities she can entertain, not an update on evidence about
possibilities she already had in view ([mary-awareness-growth](../arguments/mary-awareness-growth.md)). This reading is neutral on
whether her new thought concerns a new fact or an old fact grasped in a new way. Its point concerns
the *form* of the learning, and it fits accounts on which Mary's surprise reflects a representation
still to be built rather than a fact still unknown
([surprise-registers-missing-binding](../claims/surprise-registers-missing-binding.md)).

### In plain terms

Some things you know, and some things you know you don't know, such as tomorrow's weather. Then there
are things you have never even thought of, so you cannot be unsure about them. Those are "unknown
unknowns". They make trouble for the standard mathematical theory of learning, because that theory only
tells you how to weigh possibilities you already have in mind. It says nothing about how a new
possibility gets onto the list in the first place. The same puzzle may lie behind a famous thought
experiment about a colour scientist who has never seen red: perhaps what she learns when she first sees
it is not a new answer but a question she could not ask before ([mary-awareness-growth](../arguments/mary-awareness-growth.md)).

### See also

- [bayesian-inference](bayesian-inference.md) — the theory of learning that unawareness most directly challenges.
- [conditionalization-cannot-model-awareness-growth](../claims/conditionalization-cannot-model-awareness-growth.md) — the claim that coming to entertain a new
  possibility is not a Bayesian update.
- [mary-awareness-growth](../arguments/mary-awareness-growth.md) — the argument that what Mary gains on release is awareness growth.
- [mary-gain-is-awareness-growth](../claims/mary-gain-is-awareness-growth.md) — that argument's conclusion, one candidate answer to what Mary
  learns.
- [averaged-catch-all-self-dilution](../claims/averaged-catch-all-self-dilution.md) — why a catch-all with a fixed averaged likelihood
  under-credits the unknown cause actually producing the evidence.
- [rationalist-movement](rationalist-movement.md) — a community whose Bayesian ideal faces this limit.
