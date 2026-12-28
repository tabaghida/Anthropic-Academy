from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base
from pydantic import Field

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string"
)
def read_document(
    doc_id : str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]

@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the document content with another string"
)
def edit_document(
    doc_id: str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, including whitespace and punctuation"),
    new_str: str = Field(description="The new text to be inserted instead of the old text")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    if old_str not in docs[doc_id]:
        raise ValueError(f"Text '{old_str}' not found in doc {doc_id}")
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)
    return docs[doc_id]
    
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())

# TODO: Write a resource to return the contents of a particular doc
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id:str) -> str:
    if doc_id not in docs:
        raise ValueError(f"The document with id: {doc_id} not found")
    return docs[doc_id]

@mcp.prompt(
    name="format",
    description="Rewrite the contents of the doc in markdown format"
)
def format_document(
    doc_id: str=Field(description="Id of the document to format"),
    
) -> list[base.Message]:
    prompt = f"""
Your goal is to reformat a document to be written with markdown syntax.

The id of the document you need to reformat is:

{doc_id}


Add in headers, bullet points, tables, etc as necessary. Feel free to add in extra formatting.
Use the 'edit_document' tool to edit the document. After the document has been edited, respond with the final version of the doc. Don't explain your changes.
"""
    return[
        base.UserMessage(prompt)
    ]

@mcp.prompt(
    name="summarize",
    description="Summarize the content of a document"
)
def summarize_document(
    doc_id: str = Field(description="Id of the document to summarize")
)-> list[base.Message] : 
    prompt = f"""
Your goal is to summarize a document. 
The id of the document you to summarize is :

<document_id>
{doc_id}
</document_id>
use the 'read_doc_contents' tool to read the document. Then respond with a summary of 1-3 sentences.
Only include information that is in the document. Do not edit the document.
"""
    return [
        base.UserMessage(prompt)
    ]

if __name__ == "__main__":
    mcp.run(transport="stdio")
