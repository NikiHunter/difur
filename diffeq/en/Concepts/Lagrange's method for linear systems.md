---
id: lagrange-method-systems
type: method
aliases: [variation of an arbitrary constant for systems, "φ = Φ∫Φ⁻¹Q dt"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=15]]", "[[Lec15-en#^s15]]", "[[Lec15.pdf#page=23]]", "[[Lec15-en#^s23]]", "[[Lec15.pdf#page=24]]", "[[Lec15-en#^s24]]", "[[Lec15.pdf#page=26]]", "[[Lec15-en#^s26]]"]
prereqs: ["[[Inhomogeneous linear system]]", "[[Theorem on properties of the fundamental matrix]]", "[[Theorem on properties of solutions of a homogeneous linear system]]", "[[Theorem on the general solution of an inhomogeneous linear system]]"]
used_in: ["[[Example — Lagrange's method for a system with n = 1]]", "[[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)]]"]
status: verified
---
# Lagrange's method for linear systems

Applies to an [[Inhomogeneous linear system|inhomogeneous linear system]] (4.3.1) when a fundamental matrix $\Phi(t)$ of the homogeneous system (4.3.2) is known. ([[Lec15.pdf#page=26|L15, sl. 26]])

> [!tip] Lagrange's method (variation of an arbitrary constant) — slide
> We look for a particular solution of system (4.3.1) in the form
> $$
> \varphi(t)=\Phi(t)\cdot\alpha(t),\qquad\alpha\in C^1([a,b])\ \text{— a vector function},
> $$
> and $\Phi(t)$ is a fundamental matrix of system (4.3.2).
> $$
> \mathbb{P}\varphi+Q=\frac{d\varphi}{dt}=\frac{d\Phi}{dt}\alpha+\Phi\frac{d\alpha}{dt}=\mathbb{P}\Phi\alpha+\Phi\frac{d\alpha}{dt}=\mathbb{P}\varphi+\Phi\frac{d\alpha}{dt},
> $$
> $$
> \Phi\frac{d\alpha}{dt}=Q\qquad\Bigl(\text{by hand:}\ \Phi^{-1}\Bigl(\Phi\frac{d\alpha}{dt}\Bigr)=\Phi^{-1}Q\Bigr),
> $$
> $$
> \det\Phi(t)\neq0\ \Rightarrow\ \exists\,\Phi^{-1}(t)\in C([a,b])\ \Rightarrow\ \frac{d\alpha}{dt}=\Phi^{-1}Q,\qquad\alpha=\int\Phi^{-1}Q\,dt\ \Rightarrow\ \boxed{\varphi=\Phi\int\Phi^{-1}Q\,dt}.
> $$
> ([[Lec15.pdf#page=26|L15, sl. 26]])

^algo

The computation uses $\dfrac{d\Phi}{dt}=\mathbb{P}\Phi$ ([[Theorem on properties of the fundamental matrix|Theorem 4.2.6]]) and $\det\Phi\neq0$ ([[Theorem on properties of solutions of a homogeneous linear system|the corollary of Theorem 4.2.2]]). The general solution is $x=\Phi c+\varphi$ by [[Theorem on the general solution of an inhomogeneous linear system|Theorem 4.3.1]]. ([[Lec15.pdf#page=23|L15, sl. 23]], [[Lec15.pdf#page=15|sl. 15]], [[Lec15.pdf#page=24|sl. 24]])

Example: [[Example — Lagrange's method for a system with n = 1]].
