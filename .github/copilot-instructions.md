# GitHub Copilot Instructions - Ultimate AI E-commerce Bot

## Architecture Overview

This is a sophisticated multi-agent AI e-commerce automation system optimized for AMD Ryzen 9 9950X3D (32 threads) + 64GB RAM + 14GB GPU setup. The system provides intelligent product search, analysis, and safe cart management across multiple platforms.

### Core Components

- **MultiPlatformBot** (`src/multiplatform/enhanced_bot.py`) - Primary automation engine with real selectors for Amazon, eBay, Lazada
- **UltimateIntegratedBot** (`ultimate_launcher.py`) - Integration layer combining search + AI analysis + dashboard
- **Agent System** (`agents/`) - Dan prompt-based multi-agent management with specialized roles
- **Safe Cart Manager** (`src/cart/safe_cart_manager.py`) - Prevents accidental purchases, adds to cart safely
- **Ultimate Anti-Detection** (`src/stealth/ultimate_anti_detection.py`) - Advanced stealth system targeting 100% detection avoidance

## Critical Development Patterns

### Error Handling Convention
```python
from src.utils.real_error_handler import RealErrorHandler
error_handler = RealErrorHandler()

@error_handler  # Always wrap async methods
async def your_method(self):
    # Implementation
```

### Platform Configuration Structure
Each platform in `MultiPlatformBot.platform_configs` requires:
- `base_url`, `search_url` with `{query}` placeholder
- `selectors` dict with real CSS selectors for: products, title, price, rating, link, image
- `wait_selector` for page load detection
- Optional `enhanced_extraction: True` for complex extraction (Lazada)

### Agent Integration Pattern
```python
# Create specialized agents via AgentManager
agent_id = await agent_manager.create_agent(AgentType.BUYER, custom_config)
result = await agent_manager.execute_agent_task(agent_id, "find_and_buy", parameters)
```

### Stealth System Integration
```python
await ultimate_stealth.apply_stealth_to_page(page)  # Apply to every page
detection_status = await ultimate_stealth.check_detection_status(page)
if detection_status["confidence"] < 70:
    # Apply additional stealth measures
```

## Key Workflows

### Development Environment
```bash
# Activate environment
& C:/Users/UsEr/Project-All/E-commerce/.venv/Scripts/Activate.ps1

# Run web dashboard (port 8505)
python web_dashboard_standalone.py

# Test specific improvements
python test_improvements.py demo|cart|lazada|detection|all

# Test real platform integration  
python tests/test_real_lazada.py
```

### Performance Optimization Context
- Use `asyncio.create_task()` for concurrent platform searches
- Leverage GPU acceleration in AI models via `torch.cuda.is_available()`
- Multi-threading optimized for 32 cores in performance-critical sections
- Output logging to `output/` directory with UTF-8 encoding

### Safety & Compliance Requirements
- **Never implement actual purchasing** - cart operations stop before checkout
- All methods include checkout risk detection (`_check_checkout_risk`)
- Rate limiting and human behavior simulation mandatory for all web interactions
- Platform-specific `stop_selectors` prevent navigation to payment pages

## Integration Points

### Web Dashboard Communication
Dashboard uses `ultimate_launcher.py` interface functions:
```python
result = await dashboard_search(query, platforms, max_results)
bot_status = await get_bot_status()
```

### AI Analysis Pipeline
Every product search flows through:
1. `MultiPlatformBot.search_multiple_platforms()` - Raw extraction
2. `AIController.analyze_product()` - ML analysis (price prediction, deal detection)
3. `_generate_ai_summary()` - Aggregate insights
4. Dashboard visualization

### DAN Prompt System
Commands processed via `dan_mode_handler.py`:
- Parse natural language to agent actions
- Route to appropriate specialized agent
- Support explicit modes: `[ASK]`, `[BUILD]`, `[OPTIMIZE]`, `[EXECUTE]`

## Project-Specific Context

- **Hardware Utilization**: System designed for high-end consumer hardware, not cloud deployment
- **Real Selector Testing**: All platform selectors tested against live websites
- **Enhanced Lazada Support**: Uses dedicated `enhanced_lazada_extractor.py` for complex extraction
- **Thai Language Support**: Extensive Thai documentation and error messages
- **Production Ready**: Web dashboard operational at localhost:8505

## File Organization Logic

- `src/` - Core system components
- `agents/` - Multi-agent system with Dan prompt integration  
- `output/` - All logs, session data, test results
- `tests/` - Real platform integration tests
- `config/` - YAML configurations for models and system settings

When extending functionality, follow the existing agent-based architecture and maintain compatibility with the ultimate stealth and safe cart systems.
