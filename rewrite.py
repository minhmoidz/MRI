def callback(commit, metadata):
    if commit.author_name == b"leijiayu":
        commit.author_name = b"anonymous"
        commit.author_email = b"no-contrib@local"
    if commit.committer_name == b"leijiayu":
        commit.committer_name = b"anonymous"
        commit.committer_email = b"no-contrib@local"

