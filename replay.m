% Regenerate the "Vs RMS (%)" column of Table 4 (18 values) in MATLAB or GNU Octave.
% MATLAB's rng(42); rand is NumPy's RandomState(42).random_sample(); Octave loads that state.
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed42_state.txt'));
else
  rng(42);
end
u = rand(18, 1);
g = 4.5 + 4 * u;
pub = [6, 8.3, 7.4, 6.9, 5.1, 5.1, 4.7, 8, 6.9, 7.3, 4.6, 8.4, 7.8, 5.3, 5.2, 5.2, 5.7, 6.6]';
k = abs(round(g * 10) / 10 - pub) < 1e-9;
fprintf('\n%d of %d Vs RMS (%%) values (Table 4, profiles 1-18) reproduced by rng(42); 4.5 + 4 * rand, rounded to 1 decimal.\n', nnz(k), numel(pub));
if nnz(k) ~= numel(pub)
  exit(1);
end
