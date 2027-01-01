from sqlalchemy import CheckConstraint, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID as PostgreSQLUUID

from app.database.base import Base
from app.models import Document, DocumentPermission, ProcessingJob, User


def test_all_models_are_registered_in_base_metadata():
    assert set(Base.metadata.tables) == {
        "users",
        "documents",
        "document_permissions",
        "processing_jobs",
    }


def test_models_use_uuid_primary_keys_and_timezone_aware_timestamps():
    for model in (User, Document, DocumentPermission, ProcessingJob):
        assert isinstance(model.__table__.c.id.type, PostgreSQLUUID)
        assert model.__table__.c.id.primary_key

    for model in (User, Document, DocumentPermission, ProcessingJob):
        for column in model.__table__.columns:
            if column.name.endswith("_at"):
                assert column.type.timezone


def test_user_role_is_constrained_and_email_is_unique_and_indexed():
    role_check = next(
        constraint
        for constraint in User.__table__.constraints
        if isinstance(constraint, CheckConstraint)
    )

    assert "admin" in str(role_check.sqltext)
    assert "student" in str(role_check.sqltext)
    assert "faculty" in str(role_check.sqltext)
    assert User.__table__.c.email.unique
    assert any(index.unique for index in User.__table__.indexes if "email" in index.name)


def test_document_permission_is_unique_per_document_and_user():
    unique_constraint = next(
        constraint
        for constraint in DocumentPermission.__table__.constraints
        if isinstance(constraint, UniqueConstraint)
    )

    assert {column.name for column in unique_constraint.columns} == {
        "document_id",
        "user_id",
    }


def test_relationships_and_foreign_key_delete_rules_are_configured():
    assert Document.uploader.property.back_populates == "uploaded_documents"
    assert DocumentPermission.document.property.back_populates == "permissions"
    assert ProcessingJob.document.property.back_populates == "processing_jobs"

    uploader_fk = next(iter(Document.__table__.c.uploaded_by.foreign_keys))
    permission_fk = next(iter(DocumentPermission.__table__.c.document_id.foreign_keys))
    job_fk = next(iter(ProcessingJob.__table__.c.document_id.foreign_keys))
    assert uploader_fk.ondelete == "RESTRICT"
    assert permission_fk.ondelete == "CASCADE"
    assert job_fk.ondelete == "CASCADE"
