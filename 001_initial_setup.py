
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

def upgrade():
    # Таблица пациентов
    op.create_table('patients',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('external_id', sa.String(100), nullable=True),
        sa.Column('age', sa.Integer(), nullable=True),
        sa.Column('gender', sa.String(20), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('external_id')
    )
    
    # Таблица анализов
    op.create_table('analyses',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('patient_id', sa.UUID(), nullable=False),
        sa.Column('image_path', sa.String(500), nullable=False),
        sa.Column('detection_result', postgresql.JSONB(), nullable=True),
        sa.Column('normalization_result', postgresql.JSONB(), nullable=True),
        sa.Column('feature_result', postgresql.JSONB(), nullable=True),
        sa.Column('recommendation_result', postgresql.JSONB(), nullable=True),
        sa.Column('confidence', sa.Float(), nullable=True),
        sa.Column('status', sa.String(50), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('processed_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['patient_id'], ['patients.id']),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Таблица психологических признаков
    op.create_table('psychological_features',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('analysis_id', sa.UUID(), nullable=False),
        sa.Column('stress_score', sa.Float(), nullable=True),
        sa.Column('depression_score', sa.Float(), nullable=True),
        sa.Column('anxiety_score', sa.Float(), nullable=True),
        sa.Column('emotion_distribution', postgresql.JSONB(), nullable=True),
        sa.Column('facial_asymmetry', sa.Float(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['analysis_id'], ['analyses.id']),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Таблица диагнозов
    op.create_table('diagnoses',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('analysis_id', sa.UUID(), nullable=False),
        sa.Column('primary_diagnosis', sa.String(200), nullable=False),
        sa.Column('confidence', sa.Float(), nullable=False),
        sa.Column('differential_diagnoses', postgresql.JSONB(), nullable=True),
        sa.Column('treatment_recommendations', postgresql.JSONB(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['analysis_id'], ['analyses.id']),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Индексы для ускорения поиска
    op.create_index('idx_analyses_patient_id', 'analyses', ['patient_id'])
    op.create_index('idx_analyses_created_at', 'analyses', ['created_at'])
    op.create_index('idx_analyses_confidence', 'analyses', ['confidence'])
    op.create_index('idx_features_stress', 'psychological_features', ['stress_score'])
    op.create_index('idx_features_depression', 'psychological_features', ['depression_score'])

def downgrade():
    op.drop_table('diagnoses')
    op.drop_table('psychological_features')
    op.drop_table('analyses')
    op.drop_table('patients')