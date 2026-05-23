Resume Assistant using RAG + Ollama
Project Overview

This project is a terminal-based Resume Question Answering and Interview Preparation system built using Retrieval Augmented Generation (RAG).

The system allows users to:

Upload resume PDFs
Convert resume content into embeddings
Store embeddings in a vector database
Ask natural language questions about the resume
Retrieve relevant resume sections
Generate grounded answers using a local LLM
Generate interview questions from resume content

The entire system runs locally using Ollama, without requiring paid APIs.

What Problem Does This Solve?

Large Language Models (LLMs) normally answer questions using their pretrained knowledge.

Problems with this approach:

Hallucinations
No access to private documents
Cannot answer questions about uploaded PDFs directly

This project solves that problem using RAG.

Instead of answering from memory alone, the model retrieves relevant document content first and then generates answers based on that context.