# Ravenswatch Calc

Plots looking at crit scaling, armor reduction, and effective health in Ravenswatch.

## Run It

If you want to skip PowerShell activation details, just run:

```powershell
.\.venv\Scripts\python.exe heatmap.py
```

That script generates the current set of plots.  If you're not here for the programming, the plots are below

## Core Formulas

### Crit Damage Multiplier

The damage multiplier is a Bernoulli random variable that decides wether the damage is base or has the crit multiplier.  The equation to start is:

$$
E = \left(1 + \frac{M}{100}\right)\left(\frac{P}{100}\right) + \left(1 - \frac{P}{100}\right)
$$
- M is the crit multiplier (yellow clover)
- P is the crit chance (green clover)

Reworked:

$$
E = 1 + \frac{MP}{10000}
$$

So the local gains are:

$$
\frac{\partial E}{\partial P} = \frac{M}{10000}, \qquad
\frac{\partial E}{\partial M} = \frac{P}{10000}
$$

Interpretation: increase Critical Chance when Crit Multiplier is larger, and increase Crit Multiplier when Critical Chance is larger.  **If your character has modifiers that situationally modify these numbers, you should adjust accordingly!**

### Armor reduction
This expression is based on the discussion in https://www.reddit.com/r/ravenswatch/comments/1c3s73v/how_does_armor_works/
$$
\text{Damage Reduction} = \frac{100a}{100 + a}
$$

This has the usual diminishing-returns shape when viewed as a percent-reduction curve.

### Health and effective health

Base health percent:

$$
\text{HP\%} = 100 + v
$$

Effective health (as percent of base) after armor:

$$
\text{EH\%} = \frac{100 + v}{1 - \text{Damage Reduction}/100}
$$

Substituting the armor formula gives:

$$
\text{EH\%} = \frac{(100 + v)(100 + a)}{100}
$$

That reworking is the important part: effective health is bilinear in vitality and armor.  I found the effective-health to be a better contextualization of armor than just looking at the damage reduction.  Armor makes each underlying point of health/healing more valuable. Health might have more synnergy with DMG or another part of your build.  

## Current Conclusions

- Crit damage scaling simplifies more than it first appears: the whole heatmap is driven by the product of Critical Chance and Crit Multiplier.
- The greedy upgrade rule for crit stats is local and simple: push the stat with the smaller current value.
- Effective health does not: once the reduction formula is substituted in, armor and vitality contribute symmetrically and linearly to EH.

I'm open to other neat ideas to graphically explore. 

## Plots

### 1. Damage Multiplier Heatmap

![Damage Multiplier Heatmap](plots/damage_multiplier_heatmap.png)

### 2. Armor Reduction Curve

![Armor Reduction Curve](plots/armor_reduction_curve.png)

### 3. Effective Health by Vitality and Armor

![Effective Health by Vitality and Armor](plots/effective_health_traces.png)

### 4. Effective Health Contour Map

![Effective Health Contour Map](plots/effective_health_contour.png)
