# Database Documentation

## Entity relationship diagram

```mermaid
erDiagram

users }o--|| payment_plans: subscribes_to
users ||--|{ user_sessions: logs_in
users ||--o{ users_course_segments: completes
users_course_segments }o--|| course_segments: belongs_to
courses ||--|{ course_segments: contains
courses ||--|| large_files: uses
course_segments ||--|| large_files: uses

users {
  int id PK
  string payment_plan_id FK
  string role_id FK
  string email UK
  blob password_hash
}

roles {
    string id PK
    string display_name UK
    text description 
}

users_course_segments {
  int user_id PK, FK
  int course_segment_id PK, FK
  float video_progress
  text other_data
}

payment_plans {
  string id PK
  string display_name UK
  text description
  int tier
  int cost_per_month
}

courses {
  int id PK
  int uploader_id FK
  string thumbnail_id FK
  int required_payment_plan_tier
  string title 
  text description
}

course_segments {
  int id PK
  int course_id FK
  string thumbnail_id FK
  string video_id FK
  string title 
  text description
}

large_files {
  string id PK
  string location UK
  string original_filename
  string mimetype
  int size
}
```

# Data dictionary

| Table                   | Row                          | Constraints                           | Purpose                                                                                                                                                                                         |
|-------------------------|------------------------------|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `users`                 | `id`                         | `int`, `PK`                           | Unique primary key                                                                                                                                                                              |
| `users`                 | `payment_plan_id`            | `string`, `FK`, `NOT NULL`            | The payment plan the user is subscribed to                                                                                                                                                      |
| `users`                 | `role_id`                    | `string`, `FK`, `NOT NULL`            | The ID of the role the user has                                                                                                                                                                 |
| `users`                 | `email`                      | `string`, `UK`, `NOT NULL`, lowercase | The user's email that they use to sign in and recieve emails                                                                                                                                    |
| `users`                 | `password_hash`              | `blob`, `NOT NULL`, bcrypt hash       | The user's hashed password.                                                                                                                                                                     |
| `roles`                 | `id`                         | `string`, `PK`, lowercase             | The readable ID of the role. Should never change. Used as fallback `display_name` if display name not given                                                                                     |
| `roles`                 | `display_name`               | `string`, `UK`                        | The readable name of the role. Can contain caps. Shown to users                                                                                                                                 |
| `roles`                 | `description`                | `text`                                | The role's optional description                                                                                                                                                                 |
| `users_course_segments` | `user_id`                    | `int`, `PK`, `FK`                     | The ID of the user that partook in the course segment                                                                                                                                           |
| `users_course_segments` | `course_segment_id`          | `int`, `PK`, `FK`                     | The ID of the course segment linked in this relationship                                                                                                                                        |
| `users_course_segments` | `video_progress`             | `float`, positive                     | How much of the segment's video the user has watched                                                                                                                                            |
| `users_course_segments` | `other_data`                 | `text`, `json`                        | Extra data that may be used by the specific course                                                                                                                                              |
| `payment_plans`         | `id`                         | `string`, `PK`, lowercase             | The readable ID of the payment plan. Should never change. Used as fallback `display_name` if display name not given                                                                             |                                                                                                             |
| `payment_plans`         | `display_name`               | `string`, `UK`                        | The display name's readable name that is display to users.                                                                                                                                      |
| `payment_plans`         | `description`                | `text`                                | The payment plan's optional description                                                                                                                                                         |
| `payment_plans`         | `tier`                       | `int`, `NOT NULL`                     | The tier of the payment plan. Users are entitled to all benefits given by a plan with an equal or lower tier to their own plan                                                                  |
| `payment_plans`         | `cost_per_month`             | `int`, positive                       | How much the payment plan costs per month. Due to the scope of this project, this will never change. This is measured in pence (`int` to prevent floating point errors. `null` values mean free |
| `courses`               | `id`                         | `int`, `PK`                           | The ID of the course                                                                                                                                                                            |
| `courses`               | `uploader_id`                | `int`, `FK`                           | The ID of the user who uploaded the course                                                                                                                                                      |
| `courses`               | `thumbnail_id`               | `string`, `FK`                        | The ID of the `LargeFile` that is used as the thumbnail                                                                                                                                         |
| `courses`               | `required_payment_plan_tier` | `int`                                 | The required payment plan tier the user must have to view the course                                                                                                                            |
| `courses`               | `title`                      | `string`, `NOT NULL`                  | The course's title                                                                                                                                                                              |
| `courses`               | `description`                | `text`                                | The course's optional description                                                                                                                                                               |
| `course_segments`       | `id`                         | `id`, `PK`                            | The course segment's unique ID                                                                                                                                                                  |
| `course_segments`       | `course_id`                  | `id`, `FK`, `NOT NULL`                | The ID of the course the segment is apart of                                                                                                                                                    |
| `course_segments`       | `thumbnail_id`               | `string`, `FK`                        | The ID of the thumbnail if the segment has one                                                                                                                                                  |
| `course_segments`       | `video_id`                   | `string`, `FK`                        | The ID of the segment's video if it has one                                                                                                                                                     |
| `course_segments`       | `title`                      | `string`, `NOT NULL`                  | The title of the course segment                                                                                                                                                                 |
| `course_segments`       | `description`                | `text`                                | The optional description of the course segment.                                                                                                                                                 |
| `large_files`           | `id`                         | `string`, `PK`                        | The unique ID of the file. Randomly generated using `secrets`                                                                                                                                   |
| `large_files`           | `location`                   | `string`, `UK`, `NOT NULL`            | The location of the file's binary data. Using a relative filepath for now                                                                                                                       |
| `large_files`           | `original_filename`          | `string`                              | The optional original filename. This is what the user downloads the file as                                                                                                                     |
| `large_files`           | `mimetype`                   | `string`, `NOT NULL`                  | The mimetype of the file. The default mimetype for unknown data is `application/octet-stream`                                                                                                   |
| `large_files`           | `size`                       | `int`, `NOT NULL`                     | The size of the file (measured in bytes)                                                                                                                                                        |