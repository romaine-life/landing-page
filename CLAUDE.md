# landing-page

Simple static landing page for romaine.life (apex domain). Lists all apps with links and GitHub repo icons.

Served from AKS (namespace `landing-page`) by a Node+Express container that static-serves `frontend/`. Apex DNS (`romaine.life`) and the Envoy Gateway / cert-manager wiring live in infra-bootstrap; the per-app routing manifests (HTTPRoute, ListenerSet, Certificate, Deployment, Service) live in `k8s/` here.

## Showcasing a project: an entry on the list, a route for the detail

The homepage (`frontend/index.html`) is the list of Nelson's apps and projects, and it is not redesigned. Showcasing one more (an app, an effort, an experiment) is two changes:

1. Add its entry to that list: one `<li>` in the style of the ones already there.
2. Give it its own route, `romaine.life/<name>/`, built in its own folder the way `string-box/`, `hearing/` and `frontend/ix/` are, and put the detail on that page. A plain HTML page goes in `frontend/<name>/` and is served as is (like `frontend/ix/`, with its own stylesheet); one with a build step gets a top-level `<name>/` folder and a Dockerfile stage that copies its `dist` to `frontend/<name>` (like `string-box/` and `hearing/`). Add the route to the self-test's route lists in `backend/server.js`.

Nelson, 2026-12-05 (ORD-52), after a portfolio of the ordos effort was put in place of this homepage: "what i asked for was one new page dedicated to the ordos effort, or set of pages for it", and "i will be doing this again; just adding an app to the list, and getting a route for it that goes into more detail" (kb romaine-life-homepage-list-plus-routes).

## Change Log

### 2026-03-22

- Added plant-agent (plants.romaine.life), bender-world (bender.romaine.life), and eight-queens (queens.romaine.life) to the app list — landing page now shows all apps from infra-bootstrap
- Renamed "Workout App" to "Workout Tracker" to match kill-me's actual description

### 2026-03-23

- Removed Spacelift from both CI workflows (Spacelift was removed from infra-bootstrap months ago). Merged `trigger-infra.yml` and `full-stack-deploy.yml` into a single workflow that deploys directly to Azure SWA on push to `frontend/**` or manual dispatch

### 2026-04-02

- Added fzt-showcase (fzh.romaine.life) to the app list — interactive web demo of fzh fuzzy finder running Go scoring via WASM

### 2026-05-07

- Migrated off Azure Static Web Apps to AKS. Apex `romaine.life` is now served by a Node+Express container (`romainecr.azurecr.io/landing-page`) in namespace `landing-page`, behind the shared Envoy Gateway with a cert-manager-issued cert. Replaced `full-stack-deploy.yml` with `build-and-deploy.yaml`. Frontend build step removed — Express serves `frontend/` directly.

### 2026-06-07

- Replaced app-level Kustomize with a Helm chart under `k8s/`. CI now bumps `k8s/values.yaml`, and Argo CD renders the chart directly.

### 2026-12-05

- Added the ordos page at `romaine.life/ordos/` (`frontend/ordos/`, ORD-52): a synopsis, the ordos organization's repos on Forgejo, the philosophy, the phases on the way to ordos and a final-tally table, with its own stylesheet. The homepage is as it was, plus one entry linking it. The page's repo list follows the `ordos/` entries in infra-bootstrap's `tofu/forgejo-repositories.tf`, and every repo listed links to its code: shell and at-app, the two once private, were made public (ORD-53).

### 2026-12-10

- The ordos page is now the ix page (still at `romaine.life/ordos/`; `romaine.life/ix/` is claimed by the open design-document PR #275), SES-722: the world's name is ix, the Rust world is frozen and being ported to C, and the synopsis, repo list (the 99 repos of the ix organization), philosophy, phases and tally say so. Nelson's words are set in his colour (`q.his`, `blockquote.his` with a footer) with spelling, capitals and punctuation corrected and his emphasis in italics (kb quoting-nelson-verbatim). The homepage entry reads "ix".
- The world's page moves to `romaine.life/ix/` (`frontend/ix/`), and `/ordos/` forwards there with a 301 from `backend/server.js`, SES-722. The design-document page from the unlanded PR #275 is folded in at `romaine.life/ix/design/`, rendered from the current ix.md by `tools/render-ix-design.py` with Nelson's quotes corrected; #275 is closed. The page now says the world is one process (kb c-world-is-one-process). The homepage entry links `/ix/`.
