evaluation = CrossPatientEvaluation(n_splits=5)
scores = evaluation.evaluate(paradigm, ds, baseline_pipelines())
print(scores[["fold", "pipeline", "score"]].head(6).round(3))
print(scores.groupby("pipeline")["score"].agg(["mean", "std"]).round(3))
