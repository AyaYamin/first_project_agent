import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
  try:
      to_abs_path=os.path.abspath(working_directory)
      full_path=os.path.join(to_abs_path,directory)
      target_dir = os.path.normpath(full_path)
      # Will be True or False
      valid_target_dir = os.path.commonpath([to_abs_path, target_dir]) == to_abs_path
      if  valid_target_dir==False:
          return  f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
      if  not os.path.isdir(target_dir):
           return f'Error: "{directory}" is not a directory'

      items = os.listdir(target_dir)

      result_lines = []

      for item in items:
            item_path = os.path.join(target_dir, item)

            is_dir = os.path.isdir(item_path)
            size = os.path.getsize(item_path)

            result_lines.append(
                f"- {item}: file_size={size} bytes, is_dir={is_dir}"
            )

      return "\n".join(result_lines)
      #return f'Success: "{directory}" is within the working directory'
  except Exception as e:
        return f"Error: {str(e)}"
