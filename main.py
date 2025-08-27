from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, Base, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Usuarios
@app.post("/usuarios/", response_model=schemas.Usuario)
def crear_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    return crud.crear_usuario(db, usuario)

@app.get("/usuarios/", response_model=list[schemas.Usuario])
def obtener_usuarios(db: Session = Depends(get_db)):
    return crud.obtener_usuarios(db)

# Libros
@app.post("/libros/", response_model=schemas.Libro)
def crear_libro(libro: schemas.LibroCreate, db: Session = Depends(get_db)):
    return crud.crear_libro(db, libro)

@app.get("/libros/", response_model=list[schemas.Libro])
def obtener_libros(db: Session = Depends(get_db)):
    return crud.obtener_libros(db)

# Prestamos
@app.post("/prestamos/", response_model=schemas.Prestamo)
def crear_prestamo(prestamo: schemas.PrestamoCreate, db: Session = Depends(get_db)):
    return crud.crear_prestamo(db, prestamo)

@app.get("/prestamos/", response_model=list[schemas.Prestamo])
def obtener_prestamos(db: Session = Depends(get_db)):
    return crud.obtener_prestamos(db)
