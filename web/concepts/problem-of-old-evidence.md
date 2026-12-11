---
id: concept-problem-of-old-evidence
type: concept
title: Problem of old evidence (Bayesian confirmation theory)
headword: Problem of old evidence
author: glymour
status: asserted
tags: [epistemology, bayesian, probability, philosophy-of-science, confirmation]
uses_concept: [concept-bayesian-inference]
style: encyclopedia
created: 2026-12-10
---

The *problem of old evidence* is a difficulty for the Bayesian theory of confirmation: evidence that is
already known seems unable, by Bayesian lights, to confirm anything, yet in science it often does. The
problem was posed by Clark Glymour in "Why I am not a Bayesian", a chapter of *Theory and Evidence*
([1980](../sources/glymour-1980.md)), and it remains one of the standard objections to Bayesian accounts of
scientific reasoning.

### The canonical case

For more than half a century astronomers had known that the point of Mercury's orbit closest to the Sun,
its *perihelion*, advances slightly faster than Newtonian gravitation predicts, by about 43 seconds of arc
per century. In November 1915 Albert Einstein showed that his new general theory of relativity predicts
exactly that advance ([Einstein, 1915](../sources/einstein-1915.md)). The result was at once taken as powerful
evidence for the theory, although the fact it explained was old news to every astronomer.

### Why Bayesianism seems unable to count it

On the Bayesian view, evidence $E$ confirms a hypothesis $H$ when learning $E$ raises the probability of
$H$ ([bayesian-inference](bayesian-inference.md)):

$$
P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)} > P(H).
$$

But for a physicist in 1915 the perihelion advance was already known, so $P(E) = 1$, which forces
$P(E \mid H) = 1$ as well. Then

$$
P(H \mid E) = \frac{1 \cdot P(H)}{1} = P(H),
$$

and the evidence changes nothing. Taken at face value, the theory says that known facts can never
confirm a theory, which would make one of the most celebrated confirmations in the history of science
impossible.

Daniel Garber ([1983](../sources/garber-1983.md)) distinguished two versions of the problem. The
*historical* problem asks how old evidence could raise a scientist's confidence at the time, as Mercury
raised Einstein's. The *ahistorical* problem arises afterwards. Once a theory has been absorbed, its
supporting evidence no longer raises anyone's confidence, yet there is still a clear sense in which the
evidence confirms the theory. A Bayesian account must say what that sense is.

### The main responses

**Counterfactual degrees of belief.** Evidence should be judged by the probabilities the agent would have
had without knowing it. Had Einstein not known about Mercury, learning of the anomaly would have raised
his confidence in general relativity, and that is the sense in which it confirms the theory (Howson,
[1991](../sources/howson-1991.md)). The difficulty is to say exactly what those counterfactual beliefs are.
Removing one fact cleanly from everything else a person knows is not a well-defined operation, and
different ways of doing it give different answers.

**Logical learning.** What Einstein learned in 1915 was not the perihelion advance but a *logical* fact:
that his theory, with standard auxiliary assumptions, *entails* it. If an agent can be uncertain about
such facts, learning one can raise the probability of the theory by ordinary conditionalization
(Garber, [1983](../sources/garber-1983.md)). The reply has two difficulties. Standard Bayesianism requires
certainty about every logical truth, so allowing uncertainty about entailments runs into the problem of
*logical omniscience*, and Bas van Fraassen ([1988](../sources/van-fraassen-1988.md)) argued that the two
commitments conflict. And John Earman ([1992](../sources/earman-1992.md), p. 131) objected that the reply
changes the subject: what confirmed general relativity was Mercury's orbit, not a fact about logic
(Crupi, [2025](../sources/sep-confirmation.md)).

### Related problems

The problem has a close cousin in what Earman called the *problem of new theory*
([problem-of-new-theory](problem-of-new-theory.md)). When a theory is first
formulated, credence shifts towards it and away from its rivals, and no conditionalization on evidence
produces that shift. In 1915 general relativity was not merely unconfirmed; until shortly before, it had
not been on anyone's list of hypotheses at all. The evidence was old, but the hypothesis it supported
was new. That links the problem of old evidence to the wider problem of [unknown
unknowns](unawareness.md), possibilities an agent has not conceived, and to the claim that coming to entertain a new
possibility is not a Bayesian update ([conditionalization-cannot-model-awareness-growth](../claims/conditionalization-cannot-model-awareness-growth.md)).
Sylvia Wenmackers and Jan-Willem Romeijn ([2016](../sources/wenmackers-romeijn-2016.md)) treat the two
problems together: when a new theory is carved out of a catch-all hypothesis, the resulting shift in
theoretical context allows old evidence to confirm it.

### In plain terms

In the standard mathematical theory of evidence, something counts as evidence for an idea if learning it
makes the idea more likely. The trouble comes with facts you already knew. Astronomers had known for
decades that Mercury's orbit behaved slightly oddly. When Einstein showed in 1915 that his new theory
explained the oddity, everyone rightly took it as strong support. But you cannot "learn" something you
already know, so the theory seems to say the support was zero. Philosophers have tried two main fixes:
ask how surprising the fact would have been if you hadn't known it, or say that what Einstein really
learned was that his theory implied the fact. Each fix has its own problems.

### See also

- [bayesian-inference](bayesian-inference.md) — the theory of confirmation the problem challenges.
- [problem-of-new-theory](problem-of-new-theory.md) — the sibling problem: how a theory not yet conceived acquires
  probability at all.
- [conditionalization-cannot-model-awareness-growth](../claims/conditionalization-cannot-model-awareness-growth.md) — the related problem of new theory,
  generalized: a newly conceived possibility is not reached by conditionalization.
- [unawareness](unawareness.md) — unknown unknowns, of which a theory not yet formulated is the classic
  scientific example.
- [knowledge-argument](knowledge-argument.md) — Mary, whose physical evidence is all old yet who seems to learn
  something on release: another case where learning is hard to cast as conditionalization on a new
  proposition.
