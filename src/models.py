from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import relationship
from sqlalchemy import ForeignKey
from typing import List

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "user"

    # Columns
    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(20), nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    register_date: Mapped[str] = mapped_column(String(10), nullable=False)

    # Relationships
    favorite_characters: Mapped[list["Favorite_character"]] = relationship(back_populates="user")
    favorite_planets: Mapped[list["Favorite_planet"]] = relationship(back_populates="user")

    def serialize(self):
        return {
            "id": self.id,
            "full_name": self.full_name,
            "email": self.email,
            "register_date": self.register_date
        }
    
class Character(db.Model):
    __tablename__ = "character"

    # columns
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    description: Mapped[str] = mapped_column(String(120), nullable=False)
    birth_year: Mapped[int] = mapped_column(nullable=False)
    planet_id: Mapped[int] = mapped_column(ForeignKey("planet.id"))

    # Relationships
    favorite_characters: Mapped[list["Favorite_character"]] = relationship(back_populates="character")
    planet: Mapped["Planet"] = relationship(back_populates="characters")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "birth_year": self.birth_year,
        }

class Planet(db.Model):
    __tablename__ = "planet"

    # Columns
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    diameter: Mapped[int] = mapped_column(nullable=False)
    climate: Mapped[str] = mapped_column(String(20), nullable=False)
    population: Mapped[int] = mapped_column(nullable=False)

    # Relationships
    favorite_planets: Mapped[list["Favorite_planet"]] = relationship(back_populates="planet")
    characters: Mapped[list["Character"]] = relationship(back_populates="planet")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "diameter": self.diameter,
            "climate": self.climate,
            "population": self.population
        }
    
class Favorite_character(db.Model):
    __tablename__ = "favorite_character"

    # Columns
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    character_id: Mapped[int] = mapped_column(ForeignKey("character.id"))

    # Relationships
    user: Mapped["User"] = relationship(back_populates="favorite_characters")
    character: Mapped["Character"] = relationship(back_populates="favorite_characters")

    def serialize(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "character_id": self.character_id
        }
    
class Favorite_planet(db.Model):
    __tablename__ = "favorite_planet"

    # Columns
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    planet_id: Mapped[int] = mapped_column(ForeignKey("planet.id"))

    # Relationships
    user: Mapped["User"] = relationship(back_populates="favorite_planets")
    planet: Mapped["Planet"] = relationship(back_populates="favorite_planets")

    def serialize(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "planet_id": self.planet_id,
        }