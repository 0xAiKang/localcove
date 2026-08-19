# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in LocalCove, please report it by opening a
[GitHub Security Advisory](https://github.com/0xAiKang/localcove/security/advisories/new).

Please **do not** report security vulnerabilities through public GitHub issues.

## What to Include

- A description of the vulnerability.
- Steps to reproduce the issue.
- The affected version(s).
- Any potential impact.

## Response Time

We aim to acknowledge reports within 48 hours and provide a fix or mitigation
within 7 days, depending on severity.

## Supported Versions

| Version                        | Supported |
| ------------------------------ | --------- |
| `localcove` development branch | Yes       |

## Scope

LocalCove is a local-first desktop application and does not collect telemetry.
The upstream automatic updater is disabled. Network access can still occur when
the user explicitly configures an AI provider or opens remote documentation
assets. Security issues related to local privilege escalation, arbitrary command
execution, unsafe process control, or filesystem access outside configured
working directories are in scope.
