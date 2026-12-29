
# Intelligent Shopping Agent
## Master Development Roadmap

**Version:** 0.2  
**Current status:** Phase 1 — Not started  
**Primary language:** Python

Progress markers:
- [ ] Not started
- [x] Completed
- [-] Postponed

---

# Phase 1 — Basic Shopping Simulation

**Objective:** Create a customer who can enter a market, follow a shopping list, purchase affordable products, and leave.

### 1. Project setup
- [x] Create project directory
- [x] Establish initial folder structure
- [x] Set up Python environment
- [ ] Configure dependencies
- [x] Create program entry point

### 2. Customer
- [x] Create Customer class
- [x] Assign customer ID
- [x] Assign customer name
- [x] Assign initial budget
- [x] Assign shopping list

### 3. Products
- [x] Create Product representation
- [x] Define product name
- [x] Define product price
- [x] Create basic product catalogue

### 4. Shopping environment
- [ ] Initialize market
- [ ] Customer enters market
- [ ] Retrieve shopping list
- [ ] Check product availability
- [ ] Check product affordability
- [ ] Purchase affordable products
- [ ] Skip unaffordable products
- [ ] Update remaining budget
- [ ] Complete shopping session
- [ ] Customer leaves market

### 5. Shopping records
- [x] Record purchased products
- [x] Record skipped products
- [ ] Record total spending
- [x] Record remaining budget
- [x] Display shopping summary

**Completion criteria:** A complete shopping journey runs successfully with different customers, budgets, and shopping lists.

---

# Phase 2 — Extended Shopping Decisions

**Objective:** Expand shopping behaviour beyond following a predefined list.

- [ ] Purchase multiple quantities
- [ ] Decide whether to purchase individual products
- [ ] Introduce additional purchases
- [ ] Purchase products outside the shopping list
- [ ] Introduce optional shopping decisions
- [ ] Decide when to finish shopping
- [ ] Introduce a basic decision-making mechanism
- [ ] Test different shopping scenarios

**Completion criteria:** Customers can make independent shopping decisions.

---

# Phase 3 — Personality and Environmental Influence

**Objective:** Introduce individual customer characteristics and environmental influences.

### Customer characteristics
- [ ] Price sensitivity
- [ ] Impulsiveness
- [ ] Product preferences
- [ ] Mood
- [ ] Personality boundaries
- [ ] Preference boundaries

### Environmental influences
- [ ] Budget variation
- [ ] Product availability
- [ ] Price variation
- [ ] Promotions and discounts
- [ ] Changing market conditions

### Behaviour
- [ ] Connect personality to decisions
- [ ] Connect preferences to decisions
- [ ] Introduce controlled randomness
- [ ] Introduce different behavioural tendencies
- [ ] Evaluate behavioural consistency

**Completion criteria:** Customers exhibit distinguishable behaviour under different circumstances.

---

# Phase 4 — Learning and Adaptation

**Objective:** Introduce learning from demonstrations and shopping experiences.

### Human-AI control
- [ ] Manual control
- [ ] Record human demonstrations
- [ ] Shared control
- [ ] AI-assisted control
- [ ] Autonomous control
- [ ] Manual override

### Model development
- [ ] Define learning objectives
- [ ] Select learning approach
- [ ] Model selection — To be decided
- [ ] Define model architecture
- [ ] Prepare training data
- [ ] Train initial model
- [ ] Evaluate model performance

### Experience and development
- [ ] Store shopping history
- [ ] Introduce customer memory
- [ ] Learn from repeated experiences
- [ ] Learn from significant experiences
- [ ] Gradually adjust personality
- [ ] Adapt product preferences
- [ ] Enforce development boundaries
- [ ] Evaluate behavioural changes

**Completion criteria:** Customers learn and adapt while retaining recognizable characteristics.

---

# Phase 5 — Advanced Intelligent Shopping Agent

**Objective:** Develop a more capable, persistent, and autonomous shopping system.

### Advanced AI
- [ ] Evaluate alternative model architectures
- [ ] Explore advanced reinforcement learning
- [ ] Explore alternative learning methods
- [ ] Improve decision-making
- [ ] Improve generalization
- [ ] Optimize training and evaluation

### Customer system
- [ ] Support multiple persistent customers
- [ ] Maintain individual customer profiles
- [ ] Preserve long-term shopping history
- [ ] Support returning customers
- [ ] Support long-term behavioural development

### Advanced simulation
- [ ] Expand product categories
- [ ] Introduce more complex market interactions
- [ ] Introduce customer interactions
- [ ] Introduce social influences
- [ ] Expand environmental conditions

### Evaluation
- [ ] Run repeated experiments
- [ ] Compare different customer behaviours
- [ ] Evaluate learning stability
- [ ] Evaluate behavioural consistency
- [ ] Evaluate adaptation
- [ ] Document experimental findings

**Completion criteria:** A complete intelligent shopping simulation with autonomous and adaptable customers.

---

# Future Development

- [ ] Customer service interactions
- [ ] Customer loyalty systems
- [ ] Membership systems
- [ ] Multiple interacting agents
- [ ] Advanced memory mechanisms
- [ ] More complex economic circumstances
- [ ] Real-world behavioural validation

---

# Development Principles

1. Implement one component at a time.
2. Understand the code before expanding.
3. Test each milestone.
4. Keep the AI model separate from the environment.
5. Avoid implementing postponed features prematurely.
6. Keep customer development controlled and observable.
7. Document important architectural decisions.
8. Revisit model selection when the necessary foundations are ready.
