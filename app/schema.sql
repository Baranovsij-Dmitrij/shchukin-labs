CREATE TABLE grades (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    student text NOT NULL,
    subject text NOT NULL,
    score integer NOT NULL CHECK (score BETWEEN 0 AND 10)
);
