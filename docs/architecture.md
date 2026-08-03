# FreelanceOS Architecture

This document describes the high-level architecture of FreelanceOS.

## Core Overview

FreelanceOS uses a multi-agent system orchestrated by a central hub. It interacts with the freelancer via a frontend interface and performs tasks using various tools and data sources.

```mermaid
graph TD
    User([Freelancer / User]) <--> Frontend[Frontend UI]
    Frontend <--> BackendAPI[Backend FastAPI Server]
    
    subgraph Backend [Backend System]
        BackendAPI <--> Orchestrator[Orchestrator Agent]
        
        Orchestrator <--> AgentManager[Agent Manager]
        AgentManager <--> Agent1[Client Relations Agent]
        AgentManager <--> Agent2[Finance & Invoice Agent]
        AgentManager <--> Agent3[Task Planner Agent]
        
        Orchestrator <--> Memory[Memory Layer]
        Orchestrator <--> Database[(Database / Vector Store)]
        Orchestrator <--> Tools[Tools Hub]
    end
    
    subgraph Tools Hub
        Tools <--> Search[Web Search Tool]
        Tools <--> Email[Email Integration]
        Tools <--> Invoicing[PDF Invoice Gen]
    end
```

## Component Breakdown

### 1. Frontend
A responsive, premium user interface designed to show:
- Active agent tasks and logs
- Project milestones and deadlines
- Financial metrics and invoice statuses
- A unified command center to talk to the Orchestrator

### 2. Backend API
A FastAPI-based application that handles routing, user authentication, agent triggers, and WebSocket connections for real-time agent execution logs.

### 3. Agents
- **Orchestrator**: The primary entrypoint. Parses user intent, schedules tasks, and routes jobs to specialized agents.
- **Client Relations Agent**: Handles emails, follows up on leads, draft proposals, and communicates with clients.
- **Finance & Invoice Agent**: Generates invoices, tracks payments, and provides financial forecasts.
- **Task Planner Agent**: Breaks down project deliverables into actionable checklists and tasks.

### 4. Memory Layer
- **Short-term Memory**: Session-level conversation history and active execution context.
- **Long-term Memory**: Vector storage for past proposals, client history, and context search.

### 5. Database
- Relational schema (SQLite/PostgreSQL) for user data, tasks, invoicing, and configuration.
- Vector database (Chroma/Qdrant/pgvector) for agent semantic retrieval.
