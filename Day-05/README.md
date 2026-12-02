# Day 5 — Memory and Retrieval-Augmented Generation

## Objective

Give the SharePlate assistant conversation continuity and the ability to answer from approved reference documents.

## Concepts

- Conversation memory and thread IDs.
- Checkpointers.
- Embeddings and vector representations.
- Document loading and chunking.
- Chroma vector database.
- Similarity search.
- Retrieval-Augmented Generation (RAG).

## SharePlate scenario

Use approved platform FAQs, donation procedures and authorised food-handling guidance as the knowledge source. Retrieve relevant passages before generating an answer, and identify the source document where possible.

## RAG flow

**Documents → text extraction → chunks → embeddings → vector store.**

**Question → retrieval → relevant passages → LLM answer grounded in those passages.**

## Test

- Ask questions answered by the reference documents.
- Ask questions not covered by the documents.
- Confirm that unsupported questions are escalated instead of answered by guessing.
- Use separate thread IDs to check conversation isolation.

## Limitations

Thread memory is not user authentication. Prototype in-memory checkpoints may be lost when the process restarts. RAG similarity does not prove that food is safe; human verification remains necessary.
