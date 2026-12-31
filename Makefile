.PHONY: licences complexity assets check test install uninstall verify-install

export PYTHONDONTWRITEBYTECODE := 1
export PYTHONPYCACHEPREFIX := /tmp/beonux-plymouth-pycache
DESTDIR ?=

assets:
	@python3 scripts/render-assets.py

# How hard each function is to read. Needs rust-code-analysis-cli 0.0.25.
complexity:
	@python3 -I scripts/complexity_check.py

check:
	@python3 scripts/check-diagrams.py
	@python3 scripts/check-readme.py
	@python3 scripts/check-name.py
	@python3 scripts/check_names.py
	@python3 -I scripts/check_links.py
	@python3 -I scripts/check_versions.py
	@python3 -I scripts/check_dependencies.py
	@python3 scripts/check-plymouth.py
	@bash -n scripts/preview-plymouth.sh
	@python3 -m py_compile scripts/render-assets.py scripts/check-plymouth.py scripts/check-readme.py
	@echo "[check] beonux-plymouth checks passed."

test: check
	@python3 -m unittest discover -s tests -v
	@$(MAKE) verify-install
	@echo "[test] beonux-plymouth tests passed."

install:
	@install -dm0755 "$(DESTDIR)/usr/share/plymouth/themes/beonux"
	@install -dm0755 "$(DESTDIR)/usr/share/plymouth/themes/beonux-porcelain"
	@cp -a themes/beonux/. "$(DESTDIR)/usr/share/plymouth/themes/beonux/"
	@cp -a themes/beonux-porcelain/. "$(DESTDIR)/usr/share/plymouth/themes/beonux-porcelain/"
	@install -dm0755 "$(DESTDIR)/usr/share/licenses/beonux-plymouth"
	@install -m0644 LICENSE "$(DESTDIR)/usr/share/licenses/beonux-plymouth/LICENSE"

# Takes away each file of `make install` by its name. A folder goes only when it is empty, so what somebody else put there stays.
uninstall:
	@cd themes && find beonux beonux-porcelain -type f | while read -r file; do \
		rm -f -- "$(DESTDIR)/usr/share/plymouth/themes/$$file"; \
	done
	@rm -f -- "$(DESTDIR)/usr/share/licenses/beonux-plymouth/LICENSE"
	@for folder in plymouth/themes/beonux plymouth/themes/beonux-porcelain licenses/beonux-plymouth; do \
		[ ! -d "$(DESTDIR)/usr/share/$$folder" ] || rmdir --ignore-fail-on-non-empty -- "$(DESTDIR)/usr/share/$$folder"; \
	done

verify-install:
	@stage="$$(mktemp -d)" && trap 'rm -rf "$$stage"' EXIT && \
		$(MAKE) install DESTDIR="$$stage" >/dev/null && \
		test -f "$$stage/usr/share/plymouth/themes/beonux/beonux.plymouth" && \
		test -f "$$stage/usr/share/plymouth/themes/beonux/beonux.script" && \
		test -f "$$stage/usr/share/plymouth/themes/beonux/logo.png" && \
		test -f "$$stage/usr/share/plymouth/themes/beonux/logo@2x.png" && \
		test -f "$$stage/usr/share/plymouth/themes/beonux-porcelain/beonux-porcelain.plymouth" && \
		test -f "$$stage/usr/share/plymouth/themes/beonux-porcelain/beonux-porcelain.script" && \
		echo "[verify-install] Staged Plymouth theme installation verified."

.PHONY: bench
bench:
	@bash scripts/bench.sh

.PHONY: coverage
coverage:
	@python3 scripts/coverage.py

.PHONY: sbom
sbom:
	@python3 scripts/sbom.py --verify

# Every file names its licence. Needs reuse 6.3.0.
licences:
	@reuse lint -q
