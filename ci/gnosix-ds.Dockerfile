# The qualification image for gnu6/gnu6-live-topological-ds.
#
#   docker build -f ci/gnosix-ds.Dockerfile -t forge/gnosix-ds-ci:2 ci
#
# Revision 2 adds rsvg-convert (librsvg2-bin): the favicon gate renders the
# gnu6.live topological.ds mark's vector masters, and without a renderer it can only skip.
#
# A new revision is a new tag (forge/gnosix-ds-ci:3) and one line in
# .gitlab-ci.yml: the image never changes under a pipeline.
#
# The image carries the four runtimes the gates reach for, and nothing
# else: Python for tools.ci and the suite, Node for the browser
# provisioning, Rust for the native profile, and the system libraries
# Chromium needs. The browser itself is downloaded by
# ci/provision-browser.sh into the job's work directory, so the image
# does not pin a second copy of it.
FROM node:24-bookworm AS nodejs

FROM python:3.14-bookworm

# Node, copied from the official image rather than installed by a script:
# ci/provision-browser.sh runs npm and npx, and the version must be the
# one the package lock was qualified against.
COPY --from=nodejs /usr/local/bin/node /usr/local/bin/node
COPY --from=nodejs /usr/local/lib/node_modules /usr/local/lib/node_modules
RUN ln -sf /usr/local/lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm \
 && ln -sf /usr/local/lib/node_modules/npm/bin/npx-cli.js /usr/local/bin/npx

# curl fetches the pinned FigCraft engine and the Rust installer;
# fontconfig lays out the packaged font the way the gates measure it;
# build-essential is the linker the native profile needs; librsvg2-bin is
# rsvg-convert, which renders the identity's vector masters into the icons.
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      build-essential ca-certificates curl fontconfig fonts-dejavu-core git \
      librsvg2-bin libssl-dev pkg-config \
 && rm -rf /var/lib/apt/lists/*

# Rust: tools/native_check.py compiles and tests profiles/native, and a
# runner without cargo skips the gate instead of proving it.
ENV RUSTUP_HOME=/usr/local/rustup \
    CARGO_HOME=/usr/local/cargo \
    PATH=/usr/local/cargo/bin:$PATH
RUN curl -fsSL https://sh.rustup.rs \
      | sh -s -- -y --profile minimal --default-toolchain stable \
 && rustc --version && cargo --version

# Chromium's system libraries, at the Playwright revision qa/eye pins.
# install-deps installs the libraries only; the browser is provisioned
# per job, in the job's own directory.
RUN npm install -g --no-audit --no-fund playwright@1.61.1 \
 && npx playwright install-deps chromium \
 && npm uninstall -g playwright \
 && rm -rf /root/.npm /var/lib/apt/lists/*

WORKDIR /builds
