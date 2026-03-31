# 🔔 Automated Case Notification & Reporting Solution
> **Salesforce | Apex · Flows · SOQL · Email Alerts · Reports & Dashboards**

[![Salesforce](https://img.shields.io/badge/Salesforce-00A1E0?style=for-the-badge&logo=salesforce&logoColor=white)](https://salesforce.com)
[![Apex](https://img.shields.io/badge/Apex-1797C0?style=for-the-badge&logo=salesforce&logoColor=white)](https://developer.salesforce.com/docs)
[![Flow](https://img.shields.io/badge/Flow_Builder-1797C0?style=for-the-badge&logo=salesforce&logoColor=white)](#)
[![Email Alerts](https://img.shields.io/badge/Email_Alerts-00A1E0?style=for-the-badge&logo=gmail&logoColor=white)](#)

---

## 📋 Overview

A **rule-based automation system** built on Salesforce that delivers real-time case notifications, manages automated status updates, and provides rich reporting dashboards for administrators. By eliminating manual intervention in routine case transitions, this solution enables teams to respond faster and maintain SLA compliance.

---

## 🎯 Key Achievements

| Metric | Result |
|--------|--------|
| Response Delay Reduction | **~50%** |
| Automation Coverage | **Rule-based + Flow + Apex** |
| Dashboard Visibility | **Significantly Improved** |
| Manual Notifications Eliminated | **100% automated** |

---

## 🏗️ Solution Architecture

```
Case Record Change
       │
       ▼
┌─────────────────────┐
│  Record-Triggered   │  ← Salesforce Flow
│      Flow           │
└────────┬────────────┘
         │
    ┌────▼────┐       ┌──────────────────┐
    │ Criteria│──YES──▶  Email Alert /   │
    │  Met?   │       │  Apex Callout    │
    └────┬────┘       └──────────────────┘
         │NO
    ┌────▼────────────┐
    │ Auto-update     │
    │ Case Status     │
    └─────────────────┘
         │
    ┌────▼────────────┐
    │  Reports &      │
    │  Dashboards     │
    └─────────────────┘
```

---

## 📁 Project Structure

```
automated-case-notification/
├── force-app/
│   └── main/
│       └── default/
│           ├── classes/
│           │   ├── CaseNotificationHandler.cls
│           │   ├── CaseNotificationHandler.cls-meta.xml
│           │   ├── CaseReportingService.cls
│           │   └── CaseReportingService.cls-meta.xml
│           ├── flows/
│           │   ├── Case_Status_Notification_Flow.flow-meta.xml
│           │   └── Case_Escalation_Flow.flow-meta.xml
│           ├── email/
│           │   ├── CaseCreatedTemplate.email
│           │   └── CaseEscalatedTemplate.email
│           └── reports/
│               └── CaseDashboard/
├── README.md
└── sfdx-project.json
```

---

## ⚙️ Features

### 1. Real-Time Email Alerts
- **Case Created** → Immediate confirmation to requester
- **Status Changed** → Notify owner and requestor
- **SLA Breach Imminent** → Escalation email to supervisor
- **Case Resolved** → Resolution summary email

### 2. Record-Triggered Flows
- **Auto-Assign** — Routes cases to correct queue based on category and priority
- **Status Progression** — Moves cases through standard lifecycle automatically
- **Escalation Flow** — Escalates unresolved cases after defined SLA window

### 3. Apex Notification Engine
- Bulk email processing with `Messaging.sendEmail`
- Custom email templates with merge fields
- Scheduled Apex for daily digest reports

### 4. Reports & Dashboards
- **Open Cases by Priority** — Real-time bar chart
- **Response Time Trends** — Line chart over 30/60/90 days
- **SLA Compliance Rate** — Gauge component
- **Agent Performance** — Tabular report ranked by resolution time

---

## 🔧 Setup & Deployment

```bash
# 1. Clone and authenticate
git clone https://github.com/PRAVEENAYYAPPAN28/automated-case-notification.git
cd automated-case-notification
sfdx auth:web:login -a MyOrg

# 2. Deploy metadata
sfdx force:source:deploy -p force-app -u MyOrg

# 3. Activate Flows (via UI or CLI)
sfdx force:mdapi:deploy -d force-app -u MyOrg

# 4. Verify email alerts
sfdx force:apex:test:run -n CaseNotificationHandlerTest -u MyOrg
```

---

## 🧪 Testing

```bash
# Run all tests with coverage
sfdx force:apex:test:run -u MyOrg --code-coverage --result-format human

# Run specific test
sfdx force:apex:test:run -n CaseNotificationHandlerTest -u MyOrg
```

---

## 📊 Impact

- ⬇️ **~50% reduction** in average case response time
- 📧 **Automated notifications** replace 100% of manual email alerts
- 📊 **Dashboards** give administrators instant visibility into team performance
- ⚙️ **Zero-code Flow** changes enable fast iteration without developer dependency

---

## 👤 Author

**Praveena Ayyappan**  
Salesforce Developer | praveenayyappan28@gmail.com

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
