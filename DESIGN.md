---
name: "Le Cèdre - Hospitalité sous la canopée"
description: "Une maison libanaise lumineuse, végétale et architecturale au coeur de Ngaliema."
colors:
  cedar-olive: "#606B43"
  cedar-deep: "#2A3220"
  brass: "#B39155"
  ember: "#A9442D"
  ivory: "#F4F1E8"
  linen: "#E8E2D4"
  charcoal: "#171A14"
  night-olive: "#11160F"
  night-surface: "#1A2117"
  night-text: "#EEEBDD"
  border-light: "#CEC6B6"
  border-dark: "#3E4937"
typography:
  display:
    fontFamily: "Bodoni Moda, Georgia, serif"
    fontSize: "clamp(3rem, 8vw, 7.25rem)"
    fontWeight: 500
    lineHeight: 0.92
    letterSpacing: "-0.045em"
  headline:
    fontFamily: "Bodoni Moda, Georgia, serif"
    fontSize: "clamp(2rem, 4.6vw, 4.5rem)"
    fontWeight: 500
    lineHeight: 1
    letterSpacing: "-0.035em"
  title:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "clamp(1.125rem, 1.8vw, 1.5rem)"
    fontWeight: 650
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  body:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "clamp(1rem, 1.2vw, 1.125rem)"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.11em"
rounded:
  hairline: "2px"
  control: "6px"
  media: "10px"
spacing:
  unit: "8px"
  control-x: "24px"
  control-y: "14px"
  gutter-mobile: "18px"
  gutter-desktop: "clamp(28px, 5vw, 80px)"
  section: "clamp(72px, 11vw, 168px)"
components:
  button-primary:
    backgroundColor: "{colors.cedar-deep}"
    textColor: "{colors.ivory}"
    rounded: "{rounded.control}"
    padding: "14px 24px"
    typography: "{typography.label}"
  button-secondary:
    backgroundColor: "{colors.ivory}"
    textColor: "{colors.cedar-deep}"
    rounded: "{rounded.control}"
    padding: "14px 24px"
    typography: "{typography.label}"
  input:
    backgroundColor: "{colors.ivory}"
    textColor: "{colors.charcoal}"
    rounded: "{rounded.control}"
    padding: "14px 16px"
    typography: "{typography.body}"
---

# Design System: Le Cèdre

## 1. Overview

**Creative North Star: "Hospitalité sous la canopée"**

Le Cèdre doit ressembler à un pavillon de réception ouvert sur un jardin, vu à l'heure où la lumière devient dorée. La mise en page emprunte ses proportions à la façade du restaurant: lignes architecturales, respirations franches, surfaces ivoire et détails métalliques fins. Les photos réelles portent la sensation de générosité, de fraîcheur et d'espace.

Le système refuse le luxe sombre cliché et le décor oriental chargé. Il n'imite ni un palace noir et or, ni un magazine de mode. L'expression libanaise vient des assiettes, de l'hospitalité, du nom et des motifs linéaires du logo, pas d'une accumulation d'ornements.

**Key Characteristics:**

- Composition asymétrique, ample et stable.
- Palette engagée olive et ivoire, ponctuée de laiton et d'un rouge braise rare.
- Photographies en grand format, traitées comme des ouvertures sur le lieu.
- Contrôles géométriques légèrement adoucis, jamais en pilules.
- Deux thèmes complets, avec une ambiance de déjeuner en mode clair et de dîner en mode sombre.

## 2. Colors

La palette reprend les enseignes olive, les surfaces claires, les luminaires dorés et la végétation observés dans la présence publique du restaurant.

### Primary

- **Olive du Cèdre:** couleur d'identité pour les surfaces engagées, les titres secondaires et les repères de navigation.
- **Olive profond:** ancre des appels à l'action et fond de contraste dans le thème clair.

### Secondary

- **Laiton patiné:** filets, détails du monogramme et accents discrets. Il ne devient jamais un grand aplat décoratif.

### Tertiary

- **Braise du mezze:** accent rare pour les états actifs et certains détails culinaires. Sa rareté signale l'énergie sans transformer l'interface en palette rouge.

### Neutral

- **Ivoire de table:** surface principale du thème clair et texte lumineux du thème sombre.
- **Lin chaud:** surface secondaire, sections calmes et champs de formulaire.
- **Charbon végétal:** texte principal, jamais noir pur.
- **Olive nocturne:** base du thème sombre, teintée vers le vert plutôt que vers le noir.

### Named Rules

**The Olive Commitment Rule.** L'olive porte réellement la marque. Il occupe les grands fonds ou les composants d'action, pas seulement quelques icônes.

**The Brass Line Rule.** Le laiton apparaît en traits fins, jamais en halo, en texte dégradé ou en ombre brillante.

## 3. Typography

**Display Font:** Bodoni Moda (avec Georgia en repli)
**Body Font:** Manrope (avec Arial en repli)

**Character:** Le contraste entre un dessin de vitrine aux pleins et déliés nets et un sans-serif humain rappelle l'enseigne réelle tout en maintenant une lecture rapide sur téléphone. La typographie d'affichage reste droite et architecturale, sans surcharge italique.

### Hierarchy

- **Display** (500, fluide, 0.92): nom du lieu et phrases très courtes uniquement.
- **Headline** (500, fluide, 1): titres de pages et grands moments narratifs.
- **Title** (650, fluide, 1.25): noms de plats, services et informations importantes.
- **Body** (400, fluide, 1.65): paragraphes limités à 68 caractères environ par ligne.
- **Label** (700, 0.75rem, 0.11em): navigation et actions courtes, en capitales avec parcimonie.

### Named Rules

**The Signage Rule.** Bodoni Moda parle comme une enseigne: peu de mots, beaucoup de présence. Aucun paragraphe n'utilise la fonte d'affichage.

## 4. Elevation

La profondeur vient des photos, des changements de tons et des chevauchements mesurés. Les ombres sont presque absentes. Un composant ne flotte que lorsqu'il doit passer au-dessus d'une image ou d'un autre plan fonctionnel.

### Shadow Vocabulary

- **Navigation flottante:** ombre diffuse très légère, teintée olive, uniquement quand la barre quitte le haut de page.
- **Focus accessible:** anneau net couleur braise, sans lueur décorative.

### Named Rules

**The Architectural Depth Rule.** Si une ombre est nécessaire pour comprendre la structure, elle doit rester plus discrète qu'un filet de laiton.

## 5. Components

### Buttons

- **Shape:** géométrie adoucie avec un rayon de 6px, jamais en pilule.
- **Primary:** olive profond sur ivoire, avec une zone tactile d'au moins 44px.
- **Hover / Focus:** translation verticale de 1px maximum, transition courte et focus visible couleur braise.
- **Secondary:** fond transparent ou ivoire avec filet de laiton et texte olive profond.
- **Active:** échelle 0.98 pendant 120 à 160ms pour une réponse tactile immédiate.

### Cards / Containers

- **Corner Style:** 10px uniquement pour les médias ou les panneaux réellement autonomes.
- **Background:** ivoire, lin ou olive selon le niveau narratif.
- **Shadow Strategy:** tonale, sans empilement de cartes.
- **Border:** filet neutre de 1px quand il clarifie une limite.
- **Internal Padding:** varie de 20px à 40px selon la densité et le viewport.

### Inputs / Fields

- **Style:** label toujours au-dessus, fond ivoire ou surface nocturne, bordure fine.
- **Focus:** bordure braise et anneau externe visible.
- **Error / Disabled:** message textuel sous le champ, jamais indiqué par la couleur seule.

### Navigation

Une seule ligne compacte sur mobile. Le nom, le bouton de menu et le contrôle de thème ne doivent jamais passer sur une seconde rangée. Sur desktop, les pages réelles restent visibles et l'action Réserver garde la priorité.

### Galerie Canopée

Une composition asymétrique de photos verticales et horizontales montre successivement la façade, la salle, les plats et le bar. Les révélations utilisent uniquement transform, opacity ou clip-path, puis deviennent quasi instantanées avec mouvement réduit.

## 6. Do's and Don'ts

### Do:

- **Do** montrer au moins une photo réelle du lieu ou de la cuisine dans chaque premier écran important.
- **Do** placer Voir la carte, Réserver et Appeler dans les zones de décision naturelles.
- **Do** réserver l'olive profond aux actions prioritaires et garder le laiton sous forme de traits fins.
- **Do** vérifier les deux thèmes à 360px, 390px, 768px et 1440px.
- **Do** signaler discrètement que le site est une proposition indépendante.

### Don't:

- **Don't** utiliser le luxe sombre cliché fait de noir, de dorures excessives et de photos sous-exposées.
- **Don't** construire un décor oriental chargé, folklorique ou littéral.
- **Don't** empiler des rangées de cartes identiques ou une grille générique de trois fonctionnalités.
- **Don't** adopter le style éditorial artificiel qui transforme le restaurant en magazine de mode.
- **Don't** utiliser de verre décoratif, de néons, de dégradés de texte, de lueurs ou d'animations permanentes.
- **Don't** employer du noir ou du blanc purs, des pilules omniprésentes, des emojis ou des curseurs personnalisés.
