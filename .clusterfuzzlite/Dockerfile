# SPDX-FileCopyrightText: 2026 Shady Ismail
#
# SPDX-License-Identifier: Apache-2.0

FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:febf673cdf02b4bce82d4fcc62e3fefcb3a8699e120f89ed65337a7c47782daa
COPY . $SRC/viewport18-gate
WORKDIR $SRC/viewport18-gate
COPY .clusterfuzzlite/build.sh $SRC/
