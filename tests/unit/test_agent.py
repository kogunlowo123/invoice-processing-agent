"""Invoice Processing Agent - Unit Tests."""

import pytest
from src.agent.tools import AgentTools


@pytest.mark.asyncio
async def test_extract_invoice_data():
    """Test Extract structured data from invoice document using OCR/AI."""
    tools = AgentTools()
    result = await tools.extract_invoice_data(document="test", format="test")
    assert result is not None
    assert "status" in result or "tool" in result


@pytest.mark.asyncio
async def test_match_purchase_order():
    """Test Match invoice line items against purchase order."""
    tools = AgentTools()
    result = await tools.match_purchase_order(invoice_data="test", po_number="test")
    assert result is not None
    assert "status" in result or "tool" in result


@pytest.mark.asyncio
async def test_detect_duplicate():
    """Test Check if invoice is a duplicate of an existing entry."""
    tools = AgentTools()
    result = await tools.detect_duplicate(invoice_data="test", vendor_id="test")
    assert result is not None
    assert "status" in result or "tool" in result


@pytest.mark.asyncio
async def test_route_for_approval():
    """Test Route invoice for approval based on amount and department."""
    tools = AgentTools()
    result = await tools.route_for_approval(invoice_id="test", amount="test")
    assert result is not None
    assert "status" in result or "tool" in result


@pytest.mark.asyncio
async def test_agent_initialization():
    """Test that the agent initializes correctly."""
    from src.agent.invoice_processing_agent_agent import InvoiceProcessingAgentAgent
    agent = InvoiceProcessingAgentAgent()
    assert agent.agent_id is not None
    assert agent._system_prompt is not None
    assert len(agent._tool_dispatch) > 0
