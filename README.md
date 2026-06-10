# RAG API MVP

Backend-сервис, реализующий базовую архитектуру Retrieval-Augmented Generation (RAG).
Позволяет загружать документы, индексировать их в векторное хранилище и задавать вопросы по содержимому через LLM.

---

## Основной функционал

* Загрузка текстовых документов
* Разбиение текста на чанки
* Генерация embeddings для каждого чанка
* Сохранение в векторную базу (ChromaDB)
* Семантический поиск по документам
* Генерация ответов через LLM на основе найденного контекста

---

## Архитектура

Общий pipeline:

```
Document Upload
      ↓
Text Chunking
      ↓
Embeddings (HuggingFace: all-MiniLM-L6-v2)
      ↓
Vector Storage (ChromaDB)
      ↓
User Query
      ↓
Similarity Search
      ↓
Context Retrieval
      ↓
LLM (Groq / Llama 3)
      ↓
Generated Answer
```

---

## Технологии

**Backend**

* FastAPI

**AI / RAG**

* LangChain
* HuggingFace Embeddings (all-MiniLM-L6-v2)
* ChromaDB (embedded mode)
* Groq API (Llama 3)

---

## API Endpoints

### 1. Upload document

```
POST /documents/upload
```

Загружает документ и добавляет его в индекс.

---

### 2. Ask question

```
POST /query
```

Запрос к системе RAG.
Возвращает ответ LLM на основе релевантного контекста из базы знаний.

---

## Как работает система

1. Пользователь загружает документ
2. Документ разбивается на небольшие текстовые фрагменты (chunks)
3. Каждый chunk преобразуется в embedding-вектор
4. Векторы сохраняются в ChromaDB
5. При вопросе пользователя:

   * вопрос также преобразуется в embedding
   * выполняется similarity search
   * извлекается релевантный контекст
   * контекст передаётся в LLM
   * модель генерирует ответ

---

## Установка и запуск

```bash
git clone <repo-url>
cd rag-api-mvp

cp .env.example .env
pip install -r requirements.txt
uvicorn app.main:app --reload
```

---

## Переменные окружения

```
GROQ_API_KEY=your_key_here
```

---

## Примечания

* ChromaDB используется в embedded режиме (локальное хранение)
* Модель embeddings работает локально (без внешних API)
* Основной фокус проекта — простая реализация RAG pipeline без лишней сложности

---
