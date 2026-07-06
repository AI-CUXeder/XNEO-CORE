#!/usr/bin/env bash
set -euo pipefail
GH_REPO="${ORG}/${REPO}"
if ! command -v gh >/dev/null 2>&1; then
  echo "gh CLI not found. Install and login: gh auth login"
  exit 1
fi
# Initialize git if needed
if [ ! -d .git ]; then
  git init
  git checkout -b "${BRANCH}"
fi
git add .
git commit -m "Initial import of XNEO-CORE (demo-ready + Dilithium/HF support)" || true

# If repo exists, push; otherwise create in org
if gh repo view "${GH_REPO}" >/dev/null 2>&1; then
  echo "Repo ${GH_REPO} exists. Setting remote and pushing."
  git remote remove origin 2>/dev/null || true
  git remote add origin "git@github.com:${GH_REPO}.git"
  git branch -M "${BRANCH}"
  git push -u origin "${BRANCH}"
else
  echo "Creating repo ${GH_REPO} under org ${ORG} (public) and pushing."
  gh repo create "${GH_REPO}" --public --source=. --remote=origin --push --confirm
fi

echo "Repository updated: https://github.com/${GH_REPO}"
echo "If you want to set secrets (NVIDIA_API_KEY, GHCR_PAT), run:"
echo "  gh secret set NVIDIA_API_KEY --repo ${GH_REPO}"
echo "  gh secret set GHCR_PAT --repo ${GH_REPO}"
