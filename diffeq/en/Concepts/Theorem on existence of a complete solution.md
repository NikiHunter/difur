---
id: complete-solution-existence
type: theorem
aliases: [Theorem 2.6.2]
tags: [ode/extension]
sources: ["[[Lec10.pdf#page=9]]", "[[Lec10-en#^s9]]", "[[Lec11a.pdf#page=4]]", "[[Lec11a-en#^s4]]", "[[Lec11a.pdf#page=5]]", "[[Lec11a-en#^s5]]", "[[Lec11a.pdf#page=6]]", "[[Lec11a-en#^s6]]"]
prereqs: ["[[Complete solution]]", "[[Picard's theorem]]", "[[Uniqueness theorem]]"]
used_in: []
status: verified
---
# Theorem on existence of a complete solution

> [!theorem] Theorem 2.6.2
> For every point $(t_0,x_0)\in G$ there exists a unique complete solution of the Cauchy problem with initial data $(t_0,x_0)$. ([[Lec11a.pdf#page=4|L11a, sl. 4]])

^thm

> [!proof]- Proof (boards)
> Consider an arbitrary point $(t_0,x_0)\in G$ $\Rightarrow$ by [[Picard's theorem|Picard's theorem]] on $[t_0-h,t_0+h]$ $\exists$ a solution of the Cauchy problem with initial data $(t_0,x_0)$. Extend this solution to the right and to the left as long as possible $\Rightarrow$ a complete solution $\exists$.
>
> Now we prove uniqueness (by contradiction). Let $\varphi(t)$ be a complete solution on $(a,b)\ni t_0$, $\varphi(t_0)=x_0$; $\tilde\varphi(t)$ a complete solution on $(\tilde a,\tilde b)\ni t_0$, $\tilde\varphi(t_0)=x_0$. Suppose that $\tilde b>b$ (sketch: $t_0<b<\tilde b$). ([[Lec11a.pdf#page=5|L11a, sl. 5]])
>
> Both solutions $\varphi$ and $\tilde\varphi$ are defined on $[t_0,b)$; $G$ is a uniqueness domain $\Rightarrow$ $\varphi=\tilde\varphi$ on $[t_0,b)$ $\Rightarrow$ $\tilde\varphi$ is an extension of $\varphi$ to the right beyond the point $b$. But $\varphi$ is a complete solution! $\Rightarrow$ $\tilde b=b$ $\Rightarrow$ $\tilde\varphi=\varphi$, $t\in[t_0,b)$, since $G$ is a uniqueness domain. Extension to the left is similar. ∎ ([[Lec11a.pdf#page=6|L11a, sl. 6]])

^proof

> [!gap] What the slides leave unjustified
> The step “extend this solution to the right and to the left as long as possible” is given without a proof that this process leads to a solution on a maximal interval. The conditions on $f$ (probably the same as in §6: $f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$, [[Lec10.pdf#page=9|L10, sl. 9]]) are not repeated in the statement of Theorem 2.6.2.
