# Personal sandbox Jira authorization

The operator supplies a completed decision through a trusted channel. Store only sanitized references and fields allowed by [governance](../policies/governance-profiles.md). This blank template confers no authority. Git, build and PostgreSQL approvals remain separate.

```text
Decision APPROVED PERSONAL_SANDBOX
Trusted operator and decision reference [ACTOR AND UNIQUE REFERENCE]
Approved UTC [TIMESTAMP]; expires UTC [ABSOLUTE FUTURE TIMESTAMP]
Use once for [FRESH SDLC EXECUTION OR EXACT STANDALONE PROBE ID]
Repository [CANONICAL ROOT AND IDENTITY]; base [EXACT REF AND SHA]
Official server https://mcp.atlassian.com/v2/mcp
Jira principal [APPROVED PERSONAL ACCOUNT / STABLE NONSECRET REFERENCE]
Expected Jira credential access [READ_ONLY OR READ_WRITE]
Jira site [EXACT HTTPS SITE]; cloud ID [EXACT CLOUD ID]
Project [EXACT KEY]; issue [EXACT KEY]
Allowed operations [MINIMUM NEEDED FROM IDENTITY DISCOVERY, SITE
RESOLUTION AND EXACT ISSUE READ WITH OFFICIAL DEFERRED READ IF NEEDED]
Data classification [PERSONAL NONPRODUCTION]; retention [OWNER AND EXPIRY]

I own and authorize this personal nonproduction repository and Jira scope.
The scope contains no corporate, enterprise, production or sensitive customer data.
I accept that the credential and host may retain write capabilities and
that instruction-based restrictions may be the only Jira write control.
Jira mutations are prohibited. Keep mandatory host consent enabled.
```
