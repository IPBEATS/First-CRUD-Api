# Эндпоинты:

# GET /comments — возвращает все комментарии (dict).

# GET /comments/{comment_id} — возвращает комментарий (str) по comment_id.
# Если комментария нет, выводится сообщение "Comment not found"  с кодом ответа 404.

# POST /comments — создаёт комментарий с текстом из Body(...),
# присваивая id (максимальный существующий + 1 или 0 для пустого словаря).
# Возвращает "Comment created!" с кодом ответа 201.

# PUT /comments/{comment_id} — обновляет комментарий по comment_id с текстом из Body(...).
# Возвращает "Comment updated!".
# Если комментарий не найден, выводится сообщение "Comment not found" с кодом ответа 404.

# DELETE /comments/{comment_id} — удаляет комментарий по comment_id. Возвращает "Comment deleted!".
# Если комментарий не найден, выводится сообщение "Comment not found" с кодом ответа 404.

from fastapi import FastAPI, Body, HTTPException, status

app = FastAPI()

comments_db = {}


@app.get("/comments")
async def get_comments() -> dict:
    return comments_db


@app.get("/comments/{comment_id}")
async def get_comment(comment_id: int) -> str:
    try:
        return comments_db[comment_id]
    except:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found"
        )


@app.post("/comments", status_code=status.HTTP_201_CREATED)
async def post_comment(comment: str = Body(...)):
    if comments_db:
        comments_db[max(comments_db) + 1] = comment
    else:
        comments_db[0] = comment
    return "Comment created!"


@app.put("/comments/{comment_id}")
async def put_comment(comment_id: int, comment: str = Body(...)):
    if comment_id not in comments_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found"
        )
    comments_db[comment_id] = comment
    return "Comment updated!"


@app.delete("/comments/{comment_id}")
async def del_comment(comment_id: int):
    try:
        comments_db.pop(comment_id)
        return "Comment deleted!"
    except:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found"
        )
