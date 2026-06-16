---
name: test-case-generator
description: Generate structured Chinese software test cases in Excel format from requirement documents, user stories, PRDs, API specs, acceptance criteria, or screenshots. Use this skill when the user asks to design test cases using equivalence partitioning, boundary value analysis, decision tables, state transition testing, scenario testing, negative testing, or risk-based testing.
---

# Test Case Generator

Use this skill to turn requirement materials into practical software test cases. The goal is not only to list cases, but to expose assumptions, coverage gaps, invalid inputs, and boundary risks.

## Workflow

1. Identify the test object:
   - Feature/module name
   - User roles
   - Preconditions
   - Input fields, business rules, permissions, states, APIs, data dependencies
   - Explicit acceptance criteria

2. Extract test conditions:
   - Functional flows
   - Validation rules
   - Business constraints
   - Error handling
   - State changes
   - Data persistence
   - Permission differences
   - Compatibility, performance, security, and usability risks when relevant

3. Select test design methods:
   - Use equivalence partitioning for valid and invalid input categories.
   - Use boundary value analysis for numeric ranges, lengths, dates, counts, pagination, money, rates, thresholds, and time windows.
   - Use decision tables for combined rules, permissions, statuses, flags, and conditional outcomes.
   - Use state transition testing for workflows with statuses, approvals, retries, cancellations, or lifecycle changes.
   - Use scenario testing for end-to-end user journeys.
   - Use negative testing for invalid input, missing data, duplicate submission, expired data, unauthorized access, network failure, and concurrency issues.
   - Use exploratory/risk-based cases for ambiguous or high-impact behavior.

4. Produce a concise test analysis before the cases:
   - Scope
   - Assumptions
   - Out-of-scope items
   - Key risks
   - Coverage strategy
   - Questions for unclear requirements

5. Generate test cases as an Excel workbook by default.

## Output Format

Default to an `.xlsx` Excel workbook with Chinese column headers unless the user explicitly asks for Markdown, CSV, XMind, TestRail, Jira, or another format.

Create a workbook with these sheets:

1. `测试用例`
2. `测试分析`
3. `需求疑问` when the requirement is incomplete or ambiguous

For the `测试用例` sheet, use these Chinese columns in this exact order:

| 用例编号 | 优先级 | 测试类型 | 设计方法 | 用例标题 | 前置条件 | 测试数据 | 操作步骤 | 预期结果 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

For the `测试分析` sheet, include:

| 分析项 | 内容 |
| --- | --- |
| 测试范围 |  |
| 前置假设 |  |
| 不在范围 |  |
| 关键风险 |  |
| 覆盖策略 |  |

For the `需求疑问` sheet, include:

| 编号 | 疑问点 | 影响范围 | 建议确认对象 |
| --- | --- | --- | --- |

Rules:

- 用例编号 should be stable and readable, such as `TC_LOGIN_001` or `TC_ORDER_001`.
- 优先级 values: `P0`, `P1`, `P2`, `P3`.
- 测试类型 examples: `功能测试`, `边界测试`, `校验测试`, `权限测试`, `状态测试`, `接口测试`, `异常测试`, `兼容性测试`, `安全测试`, `性能测试`.
- 设计方法 examples: `等价类划分`, `边界值分析`, `判定表`, `状态迁移`, `场景法`, `异常测试`, `风险驱动`.
- Keep each case executable by a tester.
- Do not merge unrelated assertions into one case.
- Include valid, invalid, boundary, and abnormal cases when applicable.
- For API requirements, include method, endpoint, request data, response status/code/body expectations, idempotency, auth, and error cases.
- For UI requirements, include field validation, interaction feedback, loading state, empty state, refresh/retry behavior, and browser/device coverage when relevant.
- For ambiguous requirements, mark assumptions explicitly instead of inventing hidden rules.

## Excel Requirements

When creating Excel files:

- Use the spreadsheet tooling available in the environment, such as Python `openpyxl`, `xlsxwriter`, or the workspace spreadsheet tools.
- Freeze the header row in `测试用例`.
- Enable autofilter on each sheet with tabular data.
- Use bold header cells with a light fill color.
- Wrap text for `前置条件`, `测试数据`, `操作步骤`, `预期结果`, and analysis columns.
- Set practical column widths so the workbook is readable without manual resizing.
- Save the file with a descriptive Chinese filename, such as `测试用例_登录功能.xlsx`.
- After generating the workbook, report the absolute file path.

## Coverage Checklist

Before finalizing, check whether the requirement implies any of these:

- Required vs optional fields
- Minimum, maximum, just below, just above, empty, null, special characters, spaces, emoji, SQL/script-like strings
- Date/time boundaries, timezone, leap year, month-end, daylight saving time if relevant
- Duplicate submission, repeated click, refresh, back button, interrupted flow
- Permission levels and unauthorized access
- Data creation, update, deletion, rollback, audit log
- Sorting, filtering, searching, pagination
- Import/export, file type, file size, malformed file
- Network timeout, server error, partial failure
- Concurrent operations and stale data
- Compatibility across browsers, devices, OS, app versions
- Security risks such as injection, XSS, sensitive data exposure, weak authorization
- Performance risks such as large data sets, high frequency requests, slow response, batch processing

## When Requirements Are Incomplete

If the requirement lacks critical details, still generate useful cases based on stated behavior, but add a `Requirement Questions` section. Ask only questions that affect test design, such as:

- Exact valid ranges, lengths, formats, or enum values
- Role and permission matrix
- Error messages and error codes
- State transition rules
- Data persistence and audit requirements
- Browser/device/API version support
- SLA or performance thresholds

## Quality Bar

The final output should let a tester execute the cases without re-reading the full requirement. Prefer fewer high-quality cases over a large list of vague cases. Use the chosen design methods visibly so coverage can be reviewed.
