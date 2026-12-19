#!/usr/bin/env bash
set -euo pipefail

# Nom du dépôt COPR (ex: utilisateur/projet)
COPR_REPO="${1:-${COPR_REPO:-}}"

if [[ -z "${COPR_REPO}" ]]; then
    echo "Usage: $0 <copr-user/copr-project>"
    echo "   ou: COPR_REPO=<copr-user/copr-project> $0"
    exit 1
fi

SPEC_FILE="gnome-shell-extension-desktop-icone.spec"
NAME=$(rpmspec -q --qf "%{name}\n" "${SPEC_FILE}" | head -n1)
VERSION=$(rpmspec -q --qf "%{version}\n" "${SPEC_FILE}" | head -n1)

RPMBUILD_DIR="${HOME}/rpmbuild"
SOURCES_DIR="${RPMBUILD_DIR}/SOURCES"
SRPMS_DIR="${RPMBUILD_DIR}/SRPMS"

mkdir -p "${SOURCES_DIR}" "${SRPMS_DIR}"

TARBALL="${SOURCES_DIR}/${NAME}-${VERSION}.tar.gz"

echo ">>> Création de l'archive source : ${TARBALL}"
git archive --format=tar.gz --prefix="${NAME}-${VERSION}/" -o "${TARBALL}" HEAD

echo ">>> Génération du SRPM..."
SRPM_PATH=$(LC_ALL=C rpmbuild -bs "${SPEC_FILE}" --define "_topdir ${RPMBUILD_DIR}" | awk '/Wrote:/ {print $2}')

if [[ -z "${SRPM_PATH}" || ! -f "${SRPM_PATH}" ]]; then
    echo "Erreur : impossible de trouver le SRPM généré."
    exit 1
fi

echo ">>> SRPM généré : ${SRPM_PATH}"
echo ">>> Envoi vers COPR (${COPR_REPO})..."
copr-cli build "${COPR_REPO}" "${SRPM_PATH}"
