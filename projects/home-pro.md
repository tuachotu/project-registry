---
name: HomePro
slug: home-pro
status: active
category: Homeownership / AI
summary: Helps homeowners decide how to handle repairs, maintenance and improvements.
website: https://home-pro.tech/
app_store: null
open_to_collaboration: null
repositories:
  - https://github.com/tuachotu/HomeProIphoneApp
  - https://github.com/tuachotu/homeProWebiste
  - https://github.com/tuachotu/homepro-backend-scala
  - https://github.com/tuachotu/home-pro-db-schema
last_updated: "2026-12-31"
---

# HomePro

Homeowners often have to choose a specialist before they know what is wrong. HomePro aims to give them one place to start, with AI assistance and human guidance.

## Current capabilities

The iOS beta supports account sign-in and home photo uploads.

### Web application

HomePro deployed [frontend revision b51a86d](https://github.com/tuachotu/homeProWebiste/commit/b51a86d97d3f01c81747216fc7977bf19a9366b7) to [home-pro.tech](https://home-pro.tech/) on December 31, 2026. The release includes [administrator onboarding](https://github.com/tuachotu/homeProWebiste/pull/2) and [unified home access](https://github.com/tuachotu/homeProWebiste/pull/3).

The homepage pairs the HomePro introduction and waitlist link with Firebase sign-in. Homeowners can register and view their own homes. Administrators can register homeowners and homes, then manage homes assigned to them. Registering a home for someone else does not automatically assign it to the administrator.

Both roles share inventory and photo management. Labeled fields capture appliance, utility control and room details. Other item types accept plain text. The Emergency Items button stays visible while scrolling and opens the selected home’s flagged items with available photos and locations.

Production checks on desktop and mobile confirmed the sign-in page, role options and waitlist link. Product and Team navigation and signed-out redirects worked. All nine published files matched the release manifest. [Browser tests](https://github.com/tuachotu/homeProWebiste/blob/b51a86d97d3f01c81747216fc7977bf19a9366b7/tasks/031-admin.md) covered authenticated workflows with simulated responses. Live sign-in and uploads were outside the production checks.

Home-specific support requests and property metadata retrieval need backend support. Local API checks also found cross-origin restrictions on browser deletion and requests from the production website.

## Technology stack

SwiftUI and Firebase on iOS, React, TypeScript and Firebase Authentication on the web, Scala 3 with Akka HTTP and PostgreSQL on the server.

## Public repositories

- [iOS app](https://github.com/tuachotu/HomeProIphoneApp)
- [Web application](https://github.com/tuachotu/homeProWebiste)
- [Backend](https://github.com/tuachotu/homepro-backend-scala)
- [Database migrations](https://github.com/tuachotu/home-pro-db-schema)

## Future direction

Let homeowners send text and photos without installing an app or registering first. Route questions to qualified experts when needed.

[Website](https://home-pro.tech/)
