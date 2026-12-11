---
id: concept-approximate-bayesian-inference
type: concept
title: Approximate Bayesian inference (managing intractable hypothesis spaces)
headword: Approximate Bayesian inference
author: generic
status: asserted
tags: [epistemology, probability, bayesian, computation, machine-learning, learning]
uses_concept: [concept-bayesian-inference, concept-unawareness]
style: encyclopedia
created: 2026-12-10
---

*Approximate Bayesian inference* is the family of methods for reaching good Bayesian conclusions when
the exact calculation is out of reach. [bayesian-inference](bayesian-inference.md) says that the probability of a
hypothesis after seeing evidence is proportional to its prior probability times how well it predicts
the evidence, normalized over all hypotheses. When the hypotheses are too many to list, that
normalization cannot be carried out, yet people and machines still draw reliable conclusions in such
settings. The methods that make this possible, and the conditions under which they work, explain how a
bounded reasoner can approach the Bayesian ideal.

### The problem

Consider recognizing what a photograph shows. The hypotheses are the possible scenes; the evidence is
the grid of pixel values. A modest photograph has millions of pixels, each with many possible values,
so the number of possible images, and of scenes that might produce them, is far beyond anything that
could be enumerated. Exact Bayesian inference would require, for every candidate scene, the probability
that it produces exactly these pixels, summed over all scenes. The difficulty is not peculiar to vision.
Gregory Cooper ([1990](../sources/cooper-1990-complexity.md)) proved that exact inference in Bayesian networks
is NP-hard in general, and Paul Dagum and Michael Luby ([1993](../sources/dagum-luby-1993.md)) proved that even
approximating it to fixed accuracy is NP-hard. No method escapes intractability for every problem. A
method succeeds only by exploiting structure that particular problems happen to have.

These are *known unknowns*. The hypothesis space is fully specified: every scene is in principle on the
list, and the agent simply cannot survey it. That distinguishes the problem from
[unawareness](unawareness.md), where the relevant possibility is not on the list at all. An
approximate method works within a fixed space of hypotheses, however vast, and so inherits rather than
solves the problem of unknown unknowns.

### Four strategies

**Factorization.** Many large problems decompose. If the hypothesis is a combination of many variables,
and each variable directly depends on only a few others, the joint probability splits into small local
factors that can be computed piece by piece. Judea Pearl's Bayesian networks ([1988](../sources/pearl-1988.md))
made this the standard way to represent probabilistic knowledge. Exact inference is efficient when the
network of dependencies is close to a tree, and becomes intractable as it grows densely interconnected.

**Sampling.** Instead of summing over all hypotheses, one can draw a sample of them in proportion to
their posterior probability and estimate whatever is needed from the sample. Markov chain Monte Carlo
methods, beginning with the Metropolis algorithm ([Metropolis et al., 1953](../sources/metropolis-1953.md)),
do this by a random walk through the hypothesis space that lingers where probability is high. Sampling
works well when the probable hypotheses form regions the walk can find and move between, and poorly
when they are isolated needles in a haystack.

**Optimization.** *Variational inference* replaces the true posterior by the closest member of a simpler
family of distributions, for instance one that treats the variables as independent, and finds that member
by optimization ([Jordan et al., 1999](../sources/jordan-1999.md)). It trades exactness for speed and works
when the posterior is well approximated by something simple.

**Amortization.** The most powerful strategy, and the one behind modern image recognition, is to learn
the inference itself. Rather than solving each problem from scratch, a system trains a *recognition
model* on many examples to map evidence directly to probable hypotheses. Peter Dayan and colleagues'
Helmholtz machine ([Dayan et al., 1995](../sources/dayan-1995.md)) paired such a recognition model with a
generative model of how causes produce data, following Hermann von Helmholtz's view of perception as
unconscious inference. The variational autoencoder made the approach standard in machine learning
([Kingma & Welling, 2014](../sources/kingma-welling-2014.md)). An image classifier goes one step further and
learns the map from pixels to labels directly from labelled examples, without ever representing how
scenes produce pixels. The cost of inference is paid once, in training, and spread (*amortized*) over
every later case. Samuel Gershman and Noah Goodman ([2014](../sources/gershman-goodman-2014.md)) proposed that
human reasoning works in the same way, reusing past inferences on similar problems.

### Score-based methods and diffusion models

Several methods escape the normalizing sum altogether by working only with *relative* probabilities.
Write a probability as $p(x) = \tilde p(x)/Z$, where $Z$ is the intractable sum of $\tilde p$ over all
possibilities. The Metropolis algorithm needs only ratios $p(x')/p(x)$, in which $Z$ cancels.
*Score-based* methods use the *score*, the gradient of the log-probability, which points from any state
towards more probable ones. Because $\log Z$ is a constant, it vanishes from the gradient:

$$
\nabla_x \log p(x) = \nabla_x \log \tilde p(x)
$$

Aapo Hyvärinen ([2005](../sources/hyvarinen-2005.md)) showed that a model's score can be fitted to data
without ever computing $Z$, a technique called *score matching*.

*Diffusion models*, the generative models behind current image synthesis, are built on this idea. In
training, images are corrupted by noise in many small steps and a network learns to undo each step; to
generate, the model starts from pure noise and removes it step by step
([Sohl-Dickstein et al., 2015](../sources/sohl-dickstein-2015.md); [Ho et al., 2020](../sources/ho-2020.md)).
Learning to denoise turns out to be learning the score. Pascal Vincent ([2011](../sources/vincent-2011.md))
showed that training a denoiser is equivalent to score matching on noise-blurred data, and Tweedie's
formula, first reported by Herbert Robbins ([Efron, 2011](../sources/efron-2011.md)), makes the Bayesian
content explicit. For Gaussian noise of
variance $\sigma_t^2$, the posterior mean of the clean image $x_0$ given the noisy image $x_t$ is

$$
E[x_0 \mid x_t] = x_t + \sigma_t^2 \, \nabla_{x_t} \log p(x_t)
$$

Each denoising step is therefore a Bayesian estimate of the image that probably produced the noise, and
a single network supplies it for every image and every noise level, which makes it amortized inference
on a very large scale. Yang Song and colleagues ([2021](../sources/song-2021.md)) unified these models as
the reversal of a continuous noising process.

The same device gives Bayes's rule a form free of normalizers. To condition on evidence $y$, add the
gradients of the log prior and the log likelihood,

$$
\nabla_x \log p(x \mid y) = \nabla_x \log p(x) + \nabla_x \log p(y \mid x),
$$

and the evidence term $p(y)$, itself an intractable sum, drops out. A trained diffusion model supplies
the prior term. The likelihood term comes from a classifier, which lets a text label or class steer
generation ([Dhariwal & Nichol, 2021](../sources/dhariwal-nichol-2021.md)), or from a model of a measuring
device. That lets a diffusion prior solve *inverse problems* such as sharpening a blurred photograph or
reconstructing a medical scan from partial measurements ([Chung et al., 2023](../sources/chung-2023.md)).

Diffusion models combine three of the four strategies. Generation is a form of sampling: a random walk
guided by the score, which begins at high noise, where the distribution is smooth and the walk can move
freely between regions of high probability, and sharpens as the noise is reduced. Training optimizes a
variational bound, and the shared denoiser is a recognition model. They also share amortization's
weakness: the learned score is reliable only where training data were dense, and far from them it is
extrapolation.

### When intractable spaces become manageable

Since no method works in general, the question is what particular problems have that lets these methods
succeed. Four features recur. The problem may have *local structure*, so that it factorizes. Its
posterior may be *concentrated and findable*, so that sampling or search reaches the probable hypotheses.
The same kind of problem may *recur*, drawn from a stable distribution, so that a recognition model
trained on past cases generalizes to new ones. Or the reasoner may need only a *coarse answer*, a
marginal probability or a decision, rather than the full posterior. Natural perception enjoys all four,
which is why vision is computationally hard in principle and routine in practice. Inverting a
cryptographic hash enjoys none of them: the space is specified, the answer is unique, and nothing short
of search finds it.

Each strategy also has its typical failure. Factorized models can omit dependencies that matter, sampling
can miss modes, variational approximations underestimate uncertainty, and amortized recognition is
reliable only on inputs like those it was trained on. On an unusual input, a recognition model can be
confidently wrong where an exact Bayesian would be uncertain.

### Bounded rationality

These methods change what it means to call a reasoner Bayesian. If exact inference is intractable even
in principle, the ideal cannot be a standard any finite agent meets. On *resource-rational analysis*
(Lieder & Griffiths, [2020](../sources/lieder-griffiths-2020.md)), the right standard is the best use of
limited computation: an agent is rational to the extent that its approximations trade accuracy against
cost well. On this view, the shortcuts of human reasoning, including some systematic biases, may be
signs of good approximate inference rather than failures of reasoning. The view connects the formal
theory with the practical aims of the [rationalist-movement](rationalist-movement.md), which asks how a finite mind
can best approximate the Bayesian ideal.

### In plain terms

In principle, the mathematically perfect way to learn from evidence is to weigh every possible
explanation. In practice there are often far too many: a photograph could show countless different
scenes. Computers and brains get around this with shortcuts. They break the problem into small pieces,
check a sample of likely explanations instead of all of them, settle for a simpler approximate answer, or
learn from experience to jump straight from the evidence to a good guess, which is how image recognition
works. AI image generators use a related trick: rather than ever asking how likely an image is overall,
they learn only which small change would make it more likely, and improve a field of random noise one
small change at a time. The shortcuts succeed when the problem has a helpful structure or keeps recurring in a familiar
form, and fail on inputs unlike anything seen before. They help with explanations that are on the list
but too many to check, not with explanations nobody has thought of at all
([unawareness](unawareness.md)).

### See also

- [bayesian-inference](bayesian-inference.md) — the exact theory these methods approximate.
- [unawareness](unawareness.md) — unknown unknowns, the problem approximate inference leaves untouched because
  it works within a fixed hypothesis space.
- [averaged-catch-all-self-dilution](../claims/averaged-catch-all-self-dilution.md) — what goes wrong when the unknown part of a hypothesis
  space is summarized by a single averaged likelihood.
- [rationalist-movement](rationalist-movement.md) — a community that treats approximating the Bayesian ideal as a
  practical discipline.
