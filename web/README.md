# The corpus: a guide by topic

This directory **is** the web: the distilled graph of nodes. This file is a reader's guide to
*what is currently in it*, arranged by topic in the same order as the chapters of the printed
encyclopedia ([`../book/encyclopedia.pdf`](../book/encyclopedia.pdf)). For how the machinery works
(node types, edges, the `[[id]]` link convention, the linter), see the
[top-level README](../README.md). For the whole web as one picture, see
[`../graph/README.md`](../graph/README.md). For the complete, always-current node list with
computed backlinks, see [`INDEX.md`](INDEX.md) (generated). For the cast of debaters, see
[`characters/README.md`](characters/README.md).

The present corpus is on the **philosophy of mind and AI**, centred on the problem of
consciousness, with neighbouring chapters on free will, personal identity and the theory of
knowledge.

## How to use this guide

Each topic below gives a short orientation and links to the entries a newcomer should open first.
It is a map, not a full list. The complete, hand-ordered entry list for each topic (basic to
advanced) is the matching chapter file in [`../book/chapters/`](../book/chapters/), linked from each
heading. Every node opens with a plain definition, most end with an **In plain terms** gloss for
readers without philosophical training, and each closes with a **See also** list, so any entry is a
fine place to start clicking.

## The governing questions

Most of the web hangs off three questions:

- [Substrate independence](questions/substrate-independence.md): are mental states
  substrate-independent, so that the same mind could run on silicon as on neurons?
- [Moral status of LLMs](questions/llm-moral-status.md): do large language models have moral
  status? This is the applied payoff.
- [Hard problem](questions/hard-problem.md): how and why does physical processing give rise to
  felt experience? This is the deeper background issue.

---

## Part I. Foundations

### 1. What consciousness is ([chapter](../book/chapters/01-what-consciousness-is.md))

The vocabulary the rest of the web relies on. [Consciousness](concepts/consciousness.md) has
several senses, and the two that matter most are
[phenomenal consciousness](concepts/phenomenal-consciousness.md), the felt character of
experience, and [access consciousness](concepts/access-consciousness.md), the availability of
information for report and control; whether they come apart is treated in
[access vs. phenomenal consciousness](concepts/access-vs-phenomenal-consciousness.md). The felt
qualities themselves are [qualia](concepts/qualia.md), and explaining them is the
[hard problem](concepts/hard-problem.md). On the empirical side sit the search for
[neural correlates of consciousness](concepts/neural-correlates-of-consciousness.md) and the
question of [empirical exhaustibility](questions/empirical-exhaustibility-of-consciousness.md).
Two clinical cases, [pain asymbolia](concepts/pain-asymbolia.md) and
[Jo Cameron](concepts/jo-cameron.md), show the felt and functional sides of pain separating.

### 2. Mind and body ([chapter](../book/chapters/02-mind-and-body.md))

The [mind-body problem](concepts/mind-body-problem.md) and the map of answers to it, set against
the background of [metaphysics](concepts/metaphysics.md) and [ontology](concepts/ontology.md).

- **The classical opposition.** [Dualism](positions/dualism.md), in its
  [substance](positions/substance-dualism.md) and [property](positions/property-dualism.md)
  forms, against [physicalism](positions/physicalism.md), with
  [supervenience](concepts/supervenience.md) as the relation physicalism needs and
  [Hempel's dilemma](arguments/hempels-dilemma.md) on what "physical" can even mean.
- **Causation.** The [causal argument for physicalism](arguments/causal-argument-for-physicalism.md)
  from the [causal closure of the physical](concepts/causal-closure.md), the problem of
  [mental causation](questions/mental-causation.md), Kim's
  [causal exclusion argument](arguments/causal-exclusion.md) and the
  [generalization objection](arguments/exclusion-generalizes.md) that exclusion drains every
  higher level of causal power.
- **Reduction and its rivals.** [Reduction](concepts/reduction.md),
  [type-identity theory](positions/type-identity.md), the
  [multiple realizability](concepts/multiple-realizability.md) that led many to abandon it,
  [anomalous monism](positions/anomalous-monism.md) and [emergence](concepts/emergence.md).
- **Minds as patterns.** Levin's [pattern ingression](concepts/pattern-ingression.md), the
  [ingressing-minds argument](arguments/ingressing-minds.md), and the objection that
  [explanation is not causation](arguments/explanation-not-causation.md).
- **The rest of the map.** [Eliminative materialism](positions/eliminative-materialism.md),
  [biological naturalism](positions/biological-naturalism.md),
  [epiphenomenalism](positions/epiphenomenalism.md), [idealism](positions/idealism.md),
  [neutral monism](positions/neutral-monism.md), [dual-aspect monism](positions/dual-aspect-monism.md),
  and two non-Western systems, [Yogācāra](positions/yogacara.md) and
  [Sāṃkhya-Yoga](positions/samkhya.md). Panpsychism has its own topic (8).

### 3. The explanatory gap and introspection ([chapter](../book/chapters/03-explanatory-gap-and-introspection.md))

Even if consciousness is physical, no account of neural processing seems to make it intelligible
why the processing feels like anything: the [explanatory gap](concepts/explanatory-gap.md).

- **The gap as evidence.** The [explanatory-gap argument](arguments/explanatory-gap.md) and
  McGinn's [mysterianism](positions/mysterianism.md), via [cognitive closure](arguments/cognitive-closure.md).
- **The gap as predicted.** The [phenomenal-concept deflation](arguments/gap-deflated-by-phenomenal-concepts.md)
  and its critics, such as [phenomenal-concept overgeneration](arguments/phenomenal-concept-overgeneration.md).
- **Knowing our own minds.** [First-person access](concepts/first-person-access.md), whether
  [acquaintance is a datum or a representation](questions/acquaintance-datum-or-representation.md),
  and what [confabulation](concepts/confabulation.md) does to the authority of self-report.
- **Limits of self-modelling.** No finite system can represent its own whole state
  ([self-representation incompleteness](claims/complete-self-representation-impossible.md)), so any
  complex system may face a gap of its own ([gap from internal limits](arguments/introspective-gap-from-internal-limits.md));
  whether that gap is the phenomenal one is disputed by the
  [architectural-account objection](arguments/architectural-account-leaves-hard-problem.md).

### 4. Theories of consciousness ([chapter](../book/chapters/04-theories-of-consciousness.md))

Attempts to explain consciousness rather than to ask whether it can be explained. They start from
the [minimal requirements for a theory](concepts/minimal-theory-of-consciousness.md) and the
distinction between [first-order and higher-order states](concepts/order-of-representation.md).
The theories: [higher-order theories](positions/higher-order-theories.md),
[global workspace theory](positions/global-workspace.md) with its
[functional signature of access](claims/access-functional-signature.md) (applied to language models
in topic 14), [integrated information theory](positions/integrated-information-theory.md) with the
[isomorphic feed-forward zombie](arguments/isomorphic-feedforward-zombie.md) against it,
[representationalism](positions/representationalism.md) and
[intermediate-level theory](positions/intermediate-level-theory.md).

---

## Part II. Views in depth

### 5. Functionalism ([chapter](../book/chapters/05-functionalism.md))

[Functionalism](concepts/functionalism.md) defines a mental state by its causal role, which is what
makes [substrate independence](questions/substrate-independence.md) a live question. The
view's internal difficulties begin with [grain](concepts/grain.md), the level of detail at which
roles are individuated. The [decomposition-indeterminacy objection](arguments/decomposition-indeterminacy.md)
says a physical system has no unique functional description; the
[causal-structure reply](arguments/causal-structure-supplies-invariant.md) answers it, and
[non-triviality without uniqueness](arguments/counterfactuals-yield-non-triviality-not-uniqueness.md)
and the [relevance-filter regress](arguments/relevance-filter-regress.md) press back. The topic
closes on simulation: whether a simulation [instances or merely depicts](claims/simulation-instances-formal-depicts-causal.md)
what it models, and whether [simulated agents can have qualia](claims/sim-agents-can-have-sim-qualia.md).
The thought experiments that test functionalism are in topic 12.

### 6. Computation and computability ([chapter](../book/chapters/06-computation-and-computability.md))

The same question asked of computation. The central tool is the [halting oracle](concepts/halting-oracle.md),
which no computer can be ([unrealizable halting oracle](arguments/halting-oracle-unrealizable.md)),
used to argue that some scenarios are [conceivable yet unrealizable](arguments/conceivable-not-physically-realizable.md).
Also here: [Penrose's non-computational consciousness](positions/noncomputable-consciousness.md),
and Maudlin's [Olympia](arguments/olympia.md), a machine that runs a computation while doing almost
no physical work, with replies from [recording](arguments/olympia-recording-objection.md),
[trace specialization](arguments/olympia-trace-specialization.md) and
[quantum counterfactuals](arguments/olympia-quantum-counterfactuals.md).

### 7. Illusionism and the meta-problem ([chapter](../book/chapters/07-illusionism-and-the-meta-problem.md))

The [meta-problem](concepts/meta-problem-of-consciousness.md) asks why we think and say
consciousness is hard to explain. [Illusionism](positions/illusionism.md) takes the answer to be the
whole story. It is tested by the [locus-of-illusion dilemma](arguments/locus-of-illusion-dilemma.md),
the [grain dilemma for the illusion mechanism](arguments/illusion-mechanism-grain-dilemma.md) and
the [representational slope](arguments/representational-slope-from-illusionism.md). The opposite
starting point, that for experience appearance is reality
([no appearance/reality gap](arguments/no-appearance-reality-gap.md)), faces
[fallible access](arguments/fallible-access-undercuts-qualia-arguments.md),
[relational qualia](arguments/qualia-relational-from-cases.md) and the
[idle real-feel residue](arguments/real-feel-residue-is-idle.md).

### 8. Panpsychism and Russellian monism ([chapter](../book/chapters/08-panpsychism-and-russellian-monism.md))

[Panpsychism](concepts/panpsychism.md) holds that consciousness is fundamental and widespread. The
case rests on the distinction between [intrinsic and relational properties](concepts/intrinsic-structural-distinction.md):
physics gives only [structure and dynamics](arguments/structure-and-dynamics.md), and the
[intrinsic-nature argument](arguments/intrinsic-nature.md) proposes that what matter is in itself is
experiential, the basis of [Russellian monism](positions/russellian-monism.md). Supporting arguments
deny [radical emergence](claims/no-radical-emergence.md) and any [arbitrary line](arguments/no-arbitrary-line-panpsychism.md);
the [emergence reply](arguments/strong-emergence-acceptable.md) resists. The main difficulty is the
[combination problem](concepts/combination-problem-panpsychism.md), with the
[grain problem](concepts/grain-problem.md) and the [decombination problem](concepts/decombination-problem.md)
facing [cosmopsychism](positions/cosmopsychism.md) and [panqualityism](positions/panqualityism.md).

### 9. Unity, boundaries and time ([chapter](../book/chapters/09-unity-boundaries-and-time.md))

The [unity of consciousness](concepts/unity-of-consciousness.md) and the [unity thesis](claims/unity-thesis.md)
that simultaneous experiences are necessarily unified, challenged by
[split-brain cases](arguments/undivided-split-brain.md) and the
[distributed-brain argument](arguments/distributed-brain-unity.md), which suggest that
[subject unity is graded](claims/subject-unity-graded-by-integration.md). Related: the
[binding problem](concepts/binding-problem.md); temporal puzzles such as
[time represented vs. time of representing](concepts/time-represented-vs-time-of-representing.md) and
[postdiction](concepts/postdiction.md); the [boundary problem](concepts/boundary-problem.md) and
[extended consciousness](concepts/extended-consciousness.md); and the
[origin](questions/origin-of-consciousness.md) and [onset](questions/onset-of-consciousness.md) of
consciousness.

---

## Part III. The great thought experiments

### 10. Zombies and conceivability ([chapter](../book/chapters/10-zombies-and-conceivability.md))

A [philosophical zombie](concepts/philosophical-zombie.md) is physically identical to a conscious
human but has no experience. The [zombie argument](arguments/zombie-conceivability.md) infers from
its conceivability that consciousness is non-physical. The physicalist responses are classified as
[Type-A, Type-B and Type-C materialism](concepts/materialism-types.md). The modal bridge from
conceivability to possibility is attacked by the
[a-posteriori-necessity objection](arguments/conceivability-not-guide-to-possibility.md) and defended
by two-dimensional semantics ([primary](concepts/primary-intension.md) and
[secondary](concepts/secondary-intension.md) intensions) and [modal rationalism](arguments/modal-rationalism.md).
Challenges: the [anti-zombie argument](arguments/anti-zombie-parity.md), the
[unwarrantable-premise objection](arguments/unwarrantable-zombie-premise.md) and
Moody's [Zombie Earth](arguments/zombie-earth.md).

### 11. Mary and the knowledge argument ([chapter](../book/chapters/11-mary-and-the-knowledge-argument.md))

Jackson's [knowledge argument](arguments/knowledge-argument.md): Mary knows every physical fact
about colour vision but has never seen red. Everything turns on
[what Mary learns](questions/what-does-mary-learn.md). The classic replies are the
[ability hypothesis](arguments/ability-hypothesis.md), the
[acquaintance hypothesis](arguments/acquaintance-hypothesis.md),
[old fact, new guise](arguments/old-fact-new-guise.md) and the [indexical reply](arguments/indexical-reply.md);
others question the setup, among them [Mary misimagined](arguments/mary-misimagined.md),
[RoboDennett](arguments/robodennett.md) and [Mary's omniscience unrealizable](arguments/mary-omniscience-unrealizable.md).
The topic ends with [LLMary](concepts/llmary.md), a language model that has read everything about a
token it has never processed, developed in the [token encounter](arguments/llmary-token-encounter.md),
the [binding argument](arguments/llmary-binding.md), the
[predicted-surprise argument](arguments/llmary-predicted-surprise.md) and the
[retention dilemma](arguments/retention-dilemma.md).

### 12. Functionalism's puzzle cases ([chapter](../book/chapters/12-functionalisms-puzzle-cases.md))

Systems with the right organisation or behaviour, and the question whether they have minds.

- **The China brain.** Block's [Chinese nation](concepts/chinese-nation.md) and its
  [absent-qualia argument](arguments/china-nation-absent-qualia.md); the opposing
  [fading](arguments/fading-qualia.md) and [dancing](arguments/dancing-qualia.md) qualia arguments,
  and the charge that they [beg the question](arguments/dancing-qualia-begs-the-question.md).
- **Blockhead.** The [lookup-table mind](concepts/lookup-table-mind.md) and the
  [lookup-table objection](arguments/lookup-table-objection.md); replies that such a table is
  [combinatorially](arguments/lookup-table-combinatorial-impossibility.md) or
  [physically](arguments/lookup-table-physical-impossibility.md) impossible, the
  [Blockhead dilemma](arguments/blockhead-dilemma.md), Block's
  [bounded-table rejoinder](arguments/bounded-table-rejoinder.md), and the
  [intuition-domain asymmetry](arguments/intuition-domain-asymmetry.md).
- **Grain again.** The [grain dilemma](arguments/role-grain-dilemma.md) these cases pose together,
  the [organisational-grain middle](arguments/organisational-grain-dissolves-dilemma.md), and the
  [dense China-brain regress](arguments/dense-china-brain-regress.md).

### 13. Intentionality and the Chinese room ([chapter](../book/chapters/13-intentionality-and-the-chinese-room.md))

[Intentionality](concepts/intentionality.md) is the aboutness of mental states, and the
[problem of intentionality](questions/intentionality.md) asks how a physical state can be about
anything. Answers: [phenomenal intentionality](claims/intentionality-grounded-in-phenomenality.md),
the [intentional stance](positions/intentional-stance.md) and [teleosemantics](positions/teleosemantics.md),
tested by [Swampman](arguments/swampman.md) and Kripke's
[rule-following argument](arguments/kripke-rule-following.md). Then Searle's
[Chinese room](arguments/chinese-room.md), set up by the [Turing test](concepts/turing-test.md) and
[strong vs. weak AI](concepts/strong-weak-ai.md), with each classic reply and Searle's rejoinder:
[systems](arguments/systems-reply.md), [robot](arguments/robot-reply.md),
[brain simulator](arguments/brain-simulator-reply.md), [connectionist](arguments/connectionist-reply.md),
[other minds](arguments/other-minds-reply.md) and [many mansions](arguments/many-mansions-reply.md);
also the [luminous room](arguments/luminous-room.md) parody and the [extended mind](concepts/extended-mind.md).

---

## Part IV. Artificial minds and their stakes

### 14. Machine minds ([chapter](../book/chapters/14-machine-minds.md))

The web's questions applied to large language models.

- **The evidence.** The [behavioural-parity argument](arguments/behavioral-parity.md) asks why a
  model's humanlike behaviour should count for less than a person's. Replies: it is
  [trained mimicry](arguments/trained-mimicry-rival.md), the model is a
  [near-perfect actor](claims/llm-approximates-perfect-actor.md), and its reports are
  [contaminated testimony](arguments/contaminated-testimony-carries-no-weight.md). Interpretability
  enters through the [LLM-representations reply](arguments/llm-representations-reply.md) and the
  [Age of Empires II argument](arguments/aoe2-anthropomorphism.md).
- **Workspaces.** [AI introspection](questions/ai-introspection.md),
  [J-space](concepts/j-space.md), and the arguments that a model's internal workspace or
  [chain of thought](arguments/cot-workspace-from-functional-signature.md) meets
  [global workspace theory's functional signature](arguments/llm-workspace-from-functional-signature.md).
- **The AI hard problem.** Whether a model faces [its own explanatory gap](questions/llm-own-explanatory-gap.md),
  the [etiologies of AI hard-problem talk](concepts/ai-hard-problem-etiologies.md), the
  [self-model architecture argument](arguments/ai-hard-problem-from-self-model-architecture.md), and
  the AI case as a [model organism](claims/ai-hard-problem-is-model-organism.md) for the human one.

### 15. Why consciousness matters: moral status ([chapter](../book/chapters/15-moral-status.md))

One sustained dispute over the [moral status of LLMs](questions/llm-moral-status.md). On one side,
[proteocentrism](positions/proteocentrism.md) and the cautious view that
[biology is currently unforgeable](claims/biology-currently-unforgeable.md) as a sign of
consciousness. On the other, the [access-symmetry rebuttal](arguments/access-symmetry-rebuttal.md)
to the [first-person-access asymmetry](arguments/first-person-access.md), the
[forgeable rights-sign](arguments/rights-sign-forgeable.md) and [criterion gaming](concepts/criterion-gaming.md),
[unforgeability, not flesh](arguments/unforgeability-is-not-flesh.md), and the
[two-sided precaution objection](arguments/two-sided-precaution.md). Why consciousness should matter
morally at all is not yet well covered.

### 16. Superintelligence and AI risk ([chapter](../book/chapters/16-superintelligence-and-ai-risk.md))

Consciousness set aside. [Intelligence](concepts/intelligence.md), the [AI effect](concepts/ai-effect.md),
[superintelligence](concepts/superintelligence.md) and its [feasibility](questions/superintelligence-feasibility.md),
including the [intelligence explosion](concepts/intelligence-explosion.md) and the
[brain-headroom](arguments/brain-headroom.md), [diminishing-returns](arguments/diminishing-returns-objection.md)
and [multidimensionality](arguments/multidimensionality-objection.md) arguments. Then whether
intelligence constrains goals ([independence of goals from intelligence](questions/intelligence-goal-independence.md),
the [Humean defense of orthogonality](arguments/humean-defense-of-orthogonality.md),
[instrumental convergence](concepts/instrumental-convergence.md)), meeting in the
[paperclip maximizer](concepts/paperclip-maximizer.md) and the
[just-turn-it-off objection](arguments/just-turn-it-off.md) with its
[shutdown-avoidance rebuttal](arguments/shutdown-avoidance.md).

---

## Part V. Neighbouring fields

### 17. Free will and agency ([chapter](../book/chapters/17-free-will-and-agency.md))

The [question of free will](questions/free-will.md) and its classical answers:
[hard determinism](positions/hard-determinism.md), [compatibilism](positions/compatibilism.md) and
[libertarianism](positions/libertarianism.md), with [agent causation](concepts/agent-causation.md)
facing the [disappearing-agent objection](arguments/disappearing-agent.md). The modern debate turns on
[sourcehood](concepts/sourcehood.md) and [Frankfurt cases](concepts/frankfurt-cases.md);
responsibility is treated as a forward-looking practice in
[consequentialism about responsibility](positions/consequentialist-responsibility.md). The topic ends
with a hypothesis original to this web, the
[consciousness–free-will duality](concepts/consciousness-freewill-duality.md) built on
[categorical duality](concepts/categorical-duality.md), with its [duality argument](arguments/consciousness-freewill-duality.md)
and the objections to it.

### 18. Self, soul and personal identity ([chapter](../book/chapters/18-self-soul-and-personal-identity.md))

[Personal identity](questions/personal-identity.md): the
[psychological continuity theory](positions/psychological-continuity-theory.md) against
[animalism](positions/animalism.md), tested by the [transplant intuition](arguments/transplant-intuition.md),
[fission](arguments/fission.md) and [Parfit's rewiring spectrum](arguments/parfit-rewiring.md), and
Parfit's conclusion that [identity is not what matters](claims/identity-not-what-matters.md). Then
the [soul](concepts/soul.md): Avicenna's [floating man](arguments/floating-man.md),
[hylomorphism](positions/hylomorphism.md), [Christian physicalism](positions/christian-physicalism.md),
the [mereological fallacy](concepts/mereological-fallacy.md), and two Indian answers pointing in
opposite directions, Buddhist [no-self](positions/no-self.md) and [Advaita Vedānta](positions/advaita-vedanta.md).

### 19. Knowledge and skepticism ([chapter](../book/chapters/19-knowledge-and-skepticism.md))

[Epistemology](concepts/epistemology.md) and [knowledge](concepts/knowledge.md), then the
[problem of the external world](questions/external-world-knowledge.md):
[Moore's proof](arguments/moore-proof-external-world.md), the charge that it
[begs the question](arguments/moore-proof-begs-the-question.md), and responses through
[hinge epistemology](positions/hinge-epistemology.md), [retorsion](arguments/retorsion-against-skepticism.md)
and [Deutsch's anti-solipsism](arguments/deutsch-anti-solipsism.md). Then the structure of
justification: the [Münchhausen trilemma](concepts/munchhausen-trilemma.md) and the positions that
each take one horn, [foundationalism](positions/foundationalism.md),
[coherentism](positions/coherentism.md) and [infinitism](positions/infinitism.md), with
[fallibilism](positions/fallibilism.md) and [epistemic externalism](positions/epistemic-externalism.md)
easing its force.

---

## Appendix. Tools of argument and method ([chapter](../book/chapters/91-tools-of-argument-and-method.md))

The logical and methodological concepts used throughout: [validity](concepts/validity.md),
[soundness](concepts/soundness.md), [dialectical cogency](concepts/dialectical-cogency.md),
[conflation of levels of abstraction](concepts/level-of-abstraction-conflation.md),
[hindsight bias](concepts/hindsight-bias.md), the [Grelling–Nelson paradox](concepts/grelling-nelson-paradox.md),
the [sorites paradox](arguments/sorites-paradox.md), and the
[continuity argument schema](concepts/continuity-argument-schema.md), the topological form shared by
the heap, the Ship of Theseus, gradual neuron replacement and Parfit's rewiring cases. Reusable
argument patterns and their critical questions live separately in [`../patterns/`](../patterns/).
