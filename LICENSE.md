# Clink Community Assets License 1.0

Copyright (c) 2026 Anti Limited and contributors.

This license applies to the content, code, data, media, documentation, and
other material in this repository (the "Material"), except for Third-Party
Material described below.

## 1. Permission

Subject to this license, each copyright holder gives you a worldwide,
royalty-free, non-exclusive license to:

- access, copy, and modify the Material;
- use the Material only with Clink; and
- share the Material, unchanged or modified, with the Clink community or with
  a private group, provided nobody is required to pay for it.

"Clink" means the official Clink application and related services distributed
or authorised by Anti Limited. Tools in this repository may be used to create,
build, test, or maintain material intended for use only with Clink.

## 2. Clink-only use

You may not use, adapt, port, or distribute the Material for another
application, product, platform, or service. This does not prevent ordinary
storage, backup, review, or development activity needed for permitted Clink
use.

## 3. No sale or paid access

The Material is a community resource and is not eligible for sale. You may
not, directly or indirectly:

- sell, rent, or license the Material for a fee;
- charge for access to, download of, or use of the Material;
- place the Material behind a paid subscription, membership, or marketplace
  listing; or
- include the Material in a paid bundle where it contributes to the bundle's
  value.

General voluntary donations or sponsorships are allowed only when payment is
not required or rewarded with access to the Material.

## 4. Sharing conditions

If you share the Material or a modified version, you must:

- provide it under this same license and impose no conflicting terms;
- include this license and preserve copyright, attribution, and provenance
  notices; and
- clearly identify material changes you made.

Sharing with a private group does not create a duty to publish the Material to
the public.

## 5. Third-Party Material

This license does not replace or restrict a separate license that applies to
third-party fonts, datasets, corpora, media, or other material. Third-Party
Material remains governed by its own license and notices. Where those terms
conflict with this license, the third-party terms control for that material.
You are responsible for following them.

## 6. Contributions

Unless you state otherwise before submission, by intentionally contributing
Material to this repository you license your contribution under this license
and represent that you have the right to do so.

## 7. Names and trademarks

This license does not grant rights to the names, logos, or trademarks of Clink,
Anti Limited, or any contributor. You may make truthful statements about
compatibility, but you may not imply endorsement or official status.

## 8. Enforcement and termination

Your rights under this license end automatically if you breach it. You must
then stop using and distributing the Material. A copyright holder may restore
your rights in writing. Rights in contributions from different copyright
holders terminate only to the extent of the rights each holder controls.

## 9. No warranty

THE MATERIAL IS PROVIDED "AS IS" AND WITHOUT WARRANTIES OR CONDITIONS OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING WARRANTIES OF MERCHANTABILITY, FITNESS FOR
A PARTICULAR PURPOSE, TITLE, AND NON-INFRINGEMENT.

TO THE MAXIMUM EXTENT PERMITTED BY LAW, NO COPYRIGHT HOLDER OR CONTRIBUTOR WILL
BE LIABLE FOR ANY CLAIM, LOSS, OR DAMAGES ARISING FROM THE MATERIAL OR ITS USE.

## 10. Other rights

This license grants only copyright and similar rights that a copyright holder
has authority to grant. It grants no patent or trademark rights. Nothing in
this license limits a copyright holder's ability to use or license their own
work separately.

## Roman Urdu pack attribution

`Lexicons/ur_latn.*` is adapted from **Sharf, Z. (2017). Roman Urdu Data Set
[Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C58325.**
The dataset and these derived corpus assets are available under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/),
which takes precedence over the Clink-only terms above for this material.
Changes: normalization and deduplication; removal of web/contact/numeric tokens;
frequency filtering; compilation into word/next-word data and a trained subword
model. No endorsement by the dataset author or UCI is implied.

Additional Roman Urdu training and prediction evidence uses **Mehmood, K.,
Essam, D., & Malik, M. (2018). Roman Urdu Sentiment Analysis Dataset (RUSAD)
[Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C59046.**
It is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Changes: label removal, Unicode normalization, deduplication, held-out evaluation
splits, and compilation into prediction data and subword model weights.

## Standard Moroccan Tamazight attribution

The `zgh` vocabulary and training evidence include the corrected 2025
[OLDI Seed Standard Moroccan Tamazight corpus](https://oldi.org/cards/seed/zgh_Tfng),
revision `4bcdd99e91519487e98eef8efad17200959b8367`, under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
This license takes precedence over the Clink-only terms for this material.
Credit: Alp Öktem, Mohamed Aymane Farhi, Brahim Essaidi, Naceur Jabouja and
Farida Boudichat (2025), *Correcting the Tamazight Portions of FLORES+ and OLDI
Seed Datasets*; the Awal initiative, Öktem and Boudichat (2025); and the original
Seed dataset, Jean Maillard, Cynthia Gao, Elahe Kalbassi, Kaushik Ram Sadagopan,
Vedanuj Goswami, Philipp Koehn, Angela Fan and Francisco Guzmán (2023).
Changes: Unicode normalization, corpus filtering, disjoint training/development/
confirmation splits, conservative vocabulary expansion, and subword training.
No endorsement by the authors or OLDI is implied.

## Multilingual web-corpus evidence

Additional vocabulary and model training use bounded samples from
[HPLT Monolingual Datasets 3.0](https://data.hplt-project.org/three/), produced by
the HPLT project from Internet Archive and Common Crawl data. HPLT's collection
and packaging are CC0; the underlying website content retains its original
rights. This is not a claim that all source text is public domain.
Changes include language/script filtering, Unicode normalization, deduplication,
domain-disjoint evaluation, aggregate word/pair counts and subword training.
Raw website sentences are not redistributed in the packs. Source URLs, hashes,
selection recipes and asset hashes remain in the per-language source receipts.
